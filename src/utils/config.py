"""Configuration management."""

import os
from dataclasses import dataclass
from typing import Optional
from dotenv import load_dotenv

load_dotenv()


@dataclass
class Config:
    """Application configuration."""
    
    # API Keys
    anthropic_api_key: str = os.getenv("ANTHROPIC_API_KEY", "")
    alpha_vantage_api_key: str = os.getenv("ALPHA_VANTAGE_API_KEY", "")
    
    # Database
    database_url: str = os.getenv("DATABASE_URL", "sqlite:///./data/market_research.db")
    
    # Server
    mcp_host: str = os.getenv("MCP_HOST", "localhost")
    mcp_port: int = int(os.getenv("MCP_PORT", "8000"))
    
    # Logging
    log_level: str = os.getenv("LOG_LEVEL", "INFO")
    debug: bool = os.getenv("DEBUG", "False").lower() == "true"
    
    # Data
    data_cache_dir: str = os.getenv("DATA_CACHE_DIR", "./data/cache")
    data_retention_days: int = int(os.getenv("DATA_RETENTION_DAYS", "30"))
    
    # Research
    market_data_source: str = os.getenv("MARKET_DATA_SOURCE", "alpha_vantage")
    competitor_lookup_enabled: bool = os.getenv("COMPETITOR_LOOKUP_ENABLED", "True").lower() == "true"
    
    # Features
    enable_caching: bool = os.getenv("ENABLE_CACHING", "True").lower() == "true"
    enable_async_processing: bool = os.getenv("ENABLE_ASYNC_PROCESSING", "True").lower() == "true"
    enable_authentication: bool = os.getenv("ENABLE_AUTHENTICATION", "True").lower() == "true"
    
    def validate(self) -> bool:
        """Validate configuration."""
        if not self.anthropic_api_key:
            raise ValueError("ANTHROPIC_API_KEY is required")
        if not self.database_url:
            raise ValueError("DATABASE_URL is required")
        return True


_config: Optional[Config] = None


def get_config() -> Config:
    """Get the global configuration."""
    global _config
    if _config is None:
        _config = Config()
        _config.validate()
    return _config


def reset_config() -> None:
    """Reset the configuration (useful for testing)."""
    global _config
    _config = None
