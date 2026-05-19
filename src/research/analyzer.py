"""Market analysis module."""

from typing import Dict, List

from src.utils.logger import get_logger
from src.utils.exceptions import (
    AnalysisError, CacheError, DataValidationError, InvalidInputError
)
from src.utils.validation import validate_market_name, validate_company_name

logger = get_logger(__name__)


class MarketAnalyzer:
    """Market analysis engine."""
    
    def __init__(self):
        """Initialize the analyzer."""
        self.cache = {}
    
    async def analyze(self, market: str) -> Dict:
        """Analyze a market."""
        try:
            # Validate input
            market = validate_market_name(market)
            logger.info(f"Analyzing market: {market}")
            
            if market in self.cache:
                logger.debug(f"Using cached analysis for {market}")
                return self.cache[market]
            
            # Placeholder for actual market analysis
            result = {
                "market": market,
                "status": "analysis_pending",
                "trends": [],
                "size": None,
                "growth_rate": None
            }
            
            # Cache the result
            try:
                self.cache[market] = result
            except Exception as e:
                logger.warning(f"Failed to cache result for {market}: {e}")
            
            return result
            
        except InvalidInputError as e:
            logger.error(f"Invalid market input: {e}")
            raise AnalysisError(f"Invalid market: {e}") from e
        except Exception as e:
            logger.error(f"Unexpected error analyzing market: {e}", exc_info=True)
            raise AnalysisError(f"Market analysis failed: {e}") from e
    
    async def get_competitors(self, company: str) -> List[Dict]:
        """Get competitor information."""
        try:
            # Validate input
            company = validate_company_name(company)
            logger.info(f"Getting competitors for: {company}")
            
            # Validate company name format
            if len(company) > 100:
                raise InvalidInputError("Company name is too long (max 100 characters)")
            
            # Placeholder for actual competitor research
            competitors = [
                {
                    "name": "Competitor 1",
                    "market_share": None,
                    "products": []
                },
                {
                    "name": "Competitor 2",
                    "market_share": None,
                    "products": []
                }
            ]
            
            if not isinstance(competitors, list):
                raise DataValidationError("Competitor data must be a list")
            
            return competitors
            
        except InvalidInputError as e:
            logger.error(f"Invalid company input: {e}")
            raise AnalysisError(f"Invalid company name: {e}") from e
        except DataValidationError as e:
            logger.error(f"Data validation error: {e}")
            raise AnalysisError(f"Invalid competitor data: {e}") from e
        except Exception as e:
            logger.error(f"Unexpected error getting competitors: {e}", exc_info=True)
            raise AnalysisError(f"Failed to get competitor information: {e}") from e
    
    async def synthesize_insights(self, data: List[Dict]) -> str:
        """Synthesize insights from data."""
        try:
            # Validate input
            if not isinstance(data, list):
                raise InvalidInputError("Data must be a list of dictionaries")
            
            if len(data) == 0:
                raise InvalidInputError("Data cannot be empty")
            
            for i, item in enumerate(data):
                if not isinstance(item, dict):
                    raise InvalidInputError(f"Data item {i} must be a dictionary, got {type(item).__name__}")
            
            logger.info(f"Synthesizing insights from {len(data)} data points")
            return "Insights synthesis in progress..."
            
        except InvalidInputError as e:
            logger.error(f"Invalid data for synthesis: {e}")
            raise AnalysisError(f"Cannot synthesize insights: {e}") from e
        except Exception as e:
            logger.error(f"Unexpected error synthesizing insights: {e}", exc_info=True)
            raise AnalysisError(f"Insight synthesis failed: {e}") from e

    async def score_market_opportunity(
        self,
        market: str,
        market_size: float,
        growth_rate: float,
        competition_level: str,
    ) -> Dict:
        """Score a market opportunity from size, growth, and competition signals."""
        try:
            market = validate_market_name(market)
            market_size = self._validate_non_negative_number(market_size, "Market size")
            growth_rate = self._validate_percentage(growth_rate, "Growth rate")
            competition_level = self._validate_competition_level(competition_level)

            size_score = self._score_market_size(market_size)
            growth_score = min(growth_rate / 30 * 100, 100)
            competition_scores = {
                "low": 100,
                "medium": 65,
                "high": 30,
            }
            competition_score = competition_scores[competition_level]

            score = round(
                (size_score * 0.35) + (growth_score * 0.45) + (competition_score * 0.20),
                1,
            )
            rating = self._rating_for_score(score)
            drivers = self._opportunity_drivers(market_size, growth_rate, competition_level)
            risks = self._opportunity_risks(market_size, growth_rate, competition_level)
            recommendation = self._recommendation_for_score(score)

            return {
                "market": market,
                "score": score,
                "rating": rating,
                "inputs": {
                    "market_size": market_size,
                    "growth_rate": growth_rate,
                    "competition_level": competition_level,
                },
                "component_scores": {
                    "market_size": round(size_score, 1),
                    "growth_rate": round(growth_score, 1),
                    "competition": competition_score,
                },
                "drivers": drivers,
                "risks": risks,
                "recommendation": recommendation,
            }

        except InvalidInputError as e:
            logger.error(f"Invalid opportunity scoring input: {e}")
            raise AnalysisError(f"Cannot score opportunity: {e}") from e
        except Exception as e:
            logger.error(f"Unexpected error scoring opportunity: {e}", exc_info=True)
            raise AnalysisError(f"Opportunity scoring failed: {e}") from e
    
    def clear_cache(self) -> None:
        """Clear the analysis cache."""
        try:
            cache_size = len(self.cache)
            self.cache.clear()
            logger.info(f"Cache cleared ({cache_size} entries removed)")
        except Exception as e:
            logger.error(f"Error clearing cache: {e}")
            raise CacheError(f"Failed to clear cache: {e}") from e

    def _validate_non_negative_number(self, value: float, field_name: str) -> float:
        """Validate a numeric input that cannot be negative."""
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise InvalidInputError(f"{field_name} must be a number")
        if value < 0:
            raise InvalidInputError(f"{field_name} cannot be negative")
        return float(value)

    def _validate_percentage(self, value: float, field_name: str) -> float:
        """Validate a percentage input."""
        value = self._validate_non_negative_number(value, field_name)
        if value > 100:
            raise InvalidInputError(f"{field_name} cannot exceed 100")
        return value

    def _validate_competition_level(self, value: str) -> str:
        """Validate competition level."""
        if not isinstance(value, str):
            raise InvalidInputError("Competition level must be a string")
        normalized = value.strip().lower()
        allowed_levels = {"low", "medium", "high"}
        if normalized not in allowed_levels:
            raise InvalidInputError("Competition level must be one of: low, medium, high")
        return normalized

    def _score_market_size(self, market_size: float) -> float:
        """Score market size using simple revenue bands."""
        if market_size >= 10_000_000_000:
            return 100
        if market_size >= 1_000_000_000:
            return 80
        if market_size >= 100_000_000:
            return 60
        if market_size >= 10_000_000:
            return 40
        return 20

    def _rating_for_score(self, score: float) -> str:
        """Convert a numeric opportunity score into a rating."""
        if score >= 80:
            return "excellent"
        if score >= 65:
            return "strong"
        if score >= 50:
            return "moderate"
        return "weak"

    def _opportunity_drivers(
        self, market_size: float, growth_rate: float, competition_level: str
    ) -> List[str]:
        """Build human-readable positive signals."""
        drivers = []
        if market_size >= 1_000_000_000:
            drivers.append("Large addressable market")
        if growth_rate >= 20:
            drivers.append("High growth momentum")
        elif growth_rate >= 10:
            drivers.append("Healthy growth profile")
        if competition_level == "low":
            drivers.append("Limited competitive pressure")
        elif competition_level == "medium":
            drivers.append("Manageable competitive intensity")
        return drivers or ["Baseline market demand identified"]

    def _opportunity_risks(
        self, market_size: float, growth_rate: float, competition_level: str
    ) -> List[str]:
        """Build human-readable risk signals."""
        risks = []
        if market_size < 100_000_000:
            risks.append("Small addressable market may limit upside")
        if growth_rate < 5:
            risks.append("Low growth may slow adoption")
        if competition_level == "high":
            risks.append("High competitive pressure may compress margins")
        return risks or ["No major scoring risks detected"]

    def _recommendation_for_score(self, score: float) -> str:
        """Create an action recommendation from the score."""
        if score >= 80:
            return "Prioritize this market for deeper research and go-to-market planning."
        if score >= 65:
            return "Advance to validation with customer interviews and competitor benchmarking."
        if score >= 50:
            return "Monitor the opportunity and validate a narrow segment before investing."
        return "Deprioritize unless strategic fit or proprietary advantage is strong."
