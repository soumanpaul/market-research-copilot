"""Application settings configuration."""

from pydantic import BaseSettings, Field
from typing import Optional


class Settings(BaseSettings):
    """Application settings."""
    
    # API Configuration
    anthropic_api_key: str = Field(..., description="Anthropic API key")
    
    # Server Configuration
    mcp_host: str = Field(default="localhost", description="MCP server host")
    mcp_port: int = Field(default=8000, description="MCP server port")
    
    # Application Configuration
    app_name: str = Field(default="Market Research Copilot", description="Application name")
    app_version: str = Field(default="0.1.0", description="Application version")
    
    # Logging
    log_level: str = Field(default="INFO", description="Log level")
    debug: bool = Field(default=False, description="Debug mode")
    
    # Data Configuration
    data_cache_dir: str = Field(default="./data/cache", description="Data cache directory")
    data_retention_days: int = Field(default=30, description="Data retention days")
    
    class Config:
        """Pydantic config."""
        env_file = ".env"
        case_sensitive = False
