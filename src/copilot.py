"""Market Research Copilot core implementation."""

import asyncio
from typing import Optional
from anthropic import Anthropic

from src.utils.logger import get_logger
from src.utils.config import get_config
from src.research.analyzer import MarketAnalyzer

logger = get_logger(__name__)


class MarketResearchCopilot:
    """Main copilot class for market research tasks."""
    
    def __init__(self):
        """Initialize the copilot."""
        self.config = get_config()
        self.client = Anthropic(api_key=self.config.anthropic_api_key)
        self.analyzer = MarketAnalyzer()
        self.conversation_history = []
        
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
                    continue
                
                response = await self.process_query(user_input, system_prompt)
                print(f"\nCopilot: {response}")
                
            except KeyboardInterrupt:
                logger.info("Session interrupted by user")
                break
            except Exception as e:
                logger.error(f"Error processing query: {e}")
                print(f"Error: {e}")
    
    async def process_query(self, query: str, system_prompt: str) -> str:
        """Process a user query and return a response."""
        logger.info(f"Processing query: {query}")
        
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
            
            # Extract response content
            assistant_message = response.content[0].text
            
            # Add assistant message to history
            self.conversation_history.append({
                "role": "assistant",
                "content": assistant_message
            })
            
            return assistant_message
            
        except Exception as e:
            logger.error(f"Error calling Claude API: {e}")
            raise
    
    async def analyze_market(self, market: str) -> dict:
        """Analyze a specific market."""
        logger.info(f"Analyzing market: {market}")
        return await self.analyzer.analyze(market)
    
    async def get_competitor_info(self, company: str) -> dict:
        """Get competitor information."""
        logger.info(f"Gathering competitor info for: {company}")
        return await self.analyzer.get_competitors(company)
