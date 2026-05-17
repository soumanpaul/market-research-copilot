"""Constants for the application."""

# API Endpoints
ALPHA_VANTAGE_BASE_URL = "https://www.alphavantage.co"

# Market data refresh intervals (in seconds)
MARKET_DATA_REFRESH_INTERVAL = 3600  # 1 hour
COMPETITOR_DATA_REFRESH_INTERVAL = 86400  # 1 day

# Cache settings
DEFAULT_CACHE_TTL = 3600
MAX_CACHE_SIZE = 1000

# Research limits
MAX_COMPETITORS_TO_TRACK = 10
MAX_MARKETS_TO_ANALYZE = 5
MAX_QUERY_LENGTH = 2000

# AI Model settings
DEFAULT_MODEL = "claude-3-5-sonnet-20241022"
DEFAULT_MAX_TOKENS = 1024
DEFAULT_TEMPERATURE = 0.7
