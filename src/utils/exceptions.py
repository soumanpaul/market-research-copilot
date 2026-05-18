"""Custom exception classes for Market Research Copilot."""


class MarketResearchException(Exception):
    """Base exception for all Market Research Copilot errors."""
    pass


class ConfigurationError(MarketResearchException):
    """Raised when there's a configuration error."""
    pass


class APIError(MarketResearchException):
    """Raised when an API call fails."""
    pass


class AuthenticationError(APIError):
    """Raised when authentication with an API fails."""
    pass


class RateLimitError(APIError):
    """Raised when API rate limit is exceeded."""
    pass


class DataValidationError(MarketResearchException):
    """Raised when data validation fails."""
    pass


class DataProcessingError(MarketResearchException):
    """Raised when data processing fails."""
    pass


class ScraperError(MarketResearchException):
    """Raised when web scraping fails."""
    pass


class AnalysisError(MarketResearchException):
    """Raised when market analysis fails."""
    pass


class InvalidInputError(MarketResearchException):
    """Raised when user input is invalid."""
    pass


class CacheError(MarketResearchException):
    """Raised when cache operations fail."""
    pass
