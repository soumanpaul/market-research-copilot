"""Market Research Copilot core implementation."""

from typing import Optional
from anthropic import Anthropic, APIError as AnthropicAPIError, APIConnectionError, RateLimitError as AnthropicRateLimitError

from src.utils.logger import get_logger
from src.utils.config import get_config
from src.research.analyzer import MarketAnalyzer
from src.research.financial_data import FinancialDataService
from src.models.database import Database
from src.models.repositories import ConversationRepository, ResearchSessionRepository
from src.utils.exceptions import (
    ConfigurationError, APIError, AuthenticationError, RateLimitError,
    InvalidInputError, AnalysisError, DataProcessingError
)
from src.utils.validation import validate_non_empty_string, validate_market_name, validate_company_name

logger = get_logger(__name__)


class MarketResearchCopilot:
    """Main copilot class for market research tasks."""
    
    def __init__(self, user_id: Optional[int] = None):
        """Initialize the copilot."""
        try:
            self.config = get_config()
            if not self.config.anthropic_api_key:
                raise ConfigurationError("ANTHROPIC_API_KEY not configured")
            
            self.client = Anthropic(api_key=self.config.anthropic_api_key)
            self.analyzer = MarketAnalyzer()
            self.financial_service = FinancialDataService()
            self.conversation_history = []
            self.user_id = user_id
            
            # Initialize database
            self.db = Database(self.config.database_url)
            self.db.create_all()
            self.db_session = None
            self.research_session_id = None
            
            logger.info("MarketResearchCopilot initialized successfully")
        except ConfigurationError as e:
            logger.error(f"Configuration error during initialization: {e}")
            raise
        except Exception as e:
            logger.error(f"Unexpected error during initialization: {e}", exc_info=True)
            raise ConfigurationError(f"Failed to initialize copilot: {e}")
        
    async def start(self) -> None:
        """Start the interactive copilot session."""
        logger.info("Copilot session started")
        
        system_prompt = """You are an expert market research analyst AI assistant. 
        You help users analyze markets, research competitors, and generate insights.
        
        You have access to market analysis tools and data. Use them to provide 
        comprehensive and actionable market intelligence."""
        
        while True:
            try:
                user_input = input("\nEnter your market research query (or 'quit' to exit): ").strip()
                
                if user_input.lower() in ['quit', 'exit', 'q']:
                    logger.info("User ended session")
                    break
                    
                if not user_input:
                    print("Please enter a valid query.")
                    continue
                
                # Validate input
                try:
                    validate_non_empty_string(user_input, "Query", max_length=1000)
                except InvalidInputError as e:
                    print(f"Invalid input: {e}")
                    continue
                
                response = await self.process_query(user_input, system_prompt)
                print(f"\nCopilot: {response}")
                
            except KeyboardInterrupt:
                logger.info("Session interrupted by user")
                break
            except APIError as e:
                logger.error(f"API error: {e}")
                print(f"API Error: {e}")
            except Exception as e:
                logger.error(f"Unexpected error processing query: {e}", exc_info=True)
                print(f"Error: {e}")
    
    async def process_query(self, query: str, system_prompt: str) -> str:
        """Process a user query and return a response."""
        logger.info(f"Processing query: {query}")
        
        try:
            # Validate input
            validate_non_empty_string(query, "Query", max_length=1000)
            
            # Add user message to history
            self.conversation_history.append({
                "role": "user",
                "content": query
            })
            
            try:
                # Call Claude API
                response = self.client.messages.create(
                    model="claude-3-5-sonnet-20241022",
                    max_tokens=1024,
                    system=system_prompt,
                    messages=self.conversation_history
                )
                
                # Validate response structure
                if not response.content or len(response.content) == 0:
                    raise APIError("Empty response from Claude API")
                
                # Extract response content
                assistant_message = response.content[0].text
                if not isinstance(assistant_message, str):
                    raise APIError(f"Invalid response type: {type(assistant_message)}")
                
                # Add assistant message to history
                self.conversation_history.append({
                    "role": "assistant",
                    "content": assistant_message
                })
                
                return assistant_message
                
            except AnthropicRateLimitError as e:
                logger.error(f"Rate limit exceeded: {e}")
                raise RateLimitError("API rate limit exceeded. Please try again later.") from e
            except APIConnectionError as e:
                logger.error(f"Connection error with Claude API: {e}")
                raise APIError(f"Connection error: {e}") from e
            except AnthropicAPIError as e:
                logger.error(f"Claude API error: {e}")
                if "authentication" in str(e).lower():
                    raise AuthenticationError("Failed to authenticate with Claude API") from e
                raise APIError(f"Claude API error: {e}") from e
                
        except InvalidInputError as e:
            logger.error(f"Input validation error: {e}")
            raise
        except APIError:
            raise
        except Exception as e:
            logger.error(f"Unexpected error in process_query: {e}", exc_info=True)
            raise APIError(f"Failed to process query: {e}") from e
    
    async def analyze_market(self, market: str) -> dict:
        """Analyze a specific market."""
        try:
            market = validate_market_name(market)
            logger.info(f"Analyzing market: {market}")
            return await self.analyzer.analyze(market)
        except InvalidInputError as e:
            logger.error(f"Invalid market name: {e}")
            raise
        except AnalysisError as e:
            logger.error(f"Market analysis failed: {e}")
            raise
        except Exception as e:
            logger.error(f"Unexpected error in analyze_market: {e}", exc_info=True)
            raise AnalysisError(f"Failed to analyze market: {e}") from e
    
    async def get_competitor_info(self, company: str) -> dict:
        """Get competitor information."""
        try:
            company = validate_company_name(company)
            logger.info(f"Gathering competitor info for: {company}")
            return await self.analyzer.get_competitors(company)
        except InvalidInputError as e:
            logger.error(f"Invalid company name: {e}")
            raise
        except AnalysisError as e:
            logger.error(f"Failed to get competitor info: {e}")
            raise
        except Exception as e:
            logger.error(f"Unexpected error in get_competitor_info: {e}", exc_info=True)
            raise AnalysisError(f"Failed to get competitor info: {e}") from e

    async def get_industry_template(self, industry: str) -> dict:
        """Get an industry-specific market research template."""
        try:
            logger.info(f"Building industry research template: {industry}")
            return await self.analyzer.get_industry_template(industry)
        except AnalysisError:
            raise
        except Exception as e:
            logger.error(f"Unexpected error in get_industry_template: {e}", exc_info=True)
            raise AnalysisError(f"Failed to build industry template: {e}") from e

    async def score_market_opportunity(
        self,
        market: str,
        market_size: float,
        growth_rate: float,
        competition_level: str,
    ) -> dict:
        """Score a market opportunity using size, growth, and competition signals."""
        try:
            logger.info(f"Scoring market opportunity: {market}")
            return await self.analyzer.score_market_opportunity(
                market,
                market_size,
                growth_rate,
                competition_level,
            )
        except AnalysisError:
            raise
        except Exception as e:
            logger.error(f"Unexpected error in score_market_opportunity: {e}", exc_info=True)
            raise AnalysisError(f"Failed to score market opportunity: {e}") from e
    
    async def start_research_session(self, title: str, description: Optional[str] = None) -> int:
        """Start a new research session with persistence."""
        try:
            if not self.user_id:
                raise AuthenticationError("User ID is required to start a research session")
            
            self.db_session = self.db.get_session()
            self.research_session_id = ResearchSessionRepository.create_session(
                self.db_session,
                self.user_id,
                title,
                description
            ).id
            
            logger.info(f"Research session started: {self.research_session_id}")
            return self.research_session_id
            
        except AuthenticationError:
            raise
        except DataProcessingError:
            raise
        except Exception as e:
            logger.error(f"Error starting research session: {e}", exc_info=True)
            raise DataProcessingError(f"Failed to start research session: {e}") from e
    
    async def save_conversation(self, role: str, content: str) -> None:
        """Save conversation to database."""
        try:
            if not self.research_session_id or not self.db_session:
                logger.debug("Conversation not saved (session not started)")
                return
            
            ConversationRepository.add_message(
                self.db_session,
                self.research_session_id,
                role,
                content
            )
            logger.debug(f"Conversation saved: {role}")
            
        except Exception as e:
            logger.error(f"Error saving conversation: {e}")
    
    async def get_market_data(self, symbol: str) -> Optional[dict]:
        """Get market data from financial sources."""
        try:
            symbol = validate_non_empty_string(symbol, "Symbol", max_length=10)
            logger.info(f"Fetching market data for: {symbol}")
            
            return await self.financial_service.get_market_data(symbol)
            
        except InvalidInputError as e:
            logger.error(f"Invalid symbol: {e}")
            raise
        except APIError as e:
            logger.error(f"Failed to fetch market data: {e}")
            raise
        except Exception as e:
            logger.error(f"Unexpected error fetching market data: {e}", exc_info=True)
            raise APIError(f"Failed to fetch market data: {e}") from e
    
    async def close(self) -> None:
        """Close all connections and cleanup."""
        try:
            if self.db_session:
                self.db_session.close()
            
            if self.financial_service:
                await self.financial_service.close()
            
            if self.db:
                self.db.close()
            
            logger.info("Copilot connections closed")
            
        except Exception as e:
            logger.error(f"Error closing connections: {e}")
