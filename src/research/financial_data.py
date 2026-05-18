"""Financial data sources integration."""

import asyncio
import aiohttp
from typing import Dict, Optional, List
from src.utils.logger import get_logger
from src.utils.config import get_config
from src.utils.exceptions import APIError, RateLimitError, DataValidationError
from src.utils.validation import validate_non_empty_string

logger = get_logger(__name__)


class AlphaVantageClient:
    """Alpha Vantage financial data API client."""
    
    BASE_URL = "https://www.alphavantage.co/query"
    
    def __init__(self, api_key: str):
        """Initialize the Alpha Vantage client."""
        if not api_key:
            raise APIError("Alpha Vantage API key is required")
        self.api_key = api_key
        self.session = None
    
    async def _get_session(self) -> aiohttp.ClientSession:
        """Get or create HTTP session."""
        if self.session is None:
            self.session = aiohttp.ClientSession()
        return self.session
    
    async def get_stock_quote(self, symbol: str) -> Optional[Dict]:
        """Get current stock quote."""
        try:
            symbol = validate_non_empty_string(symbol, "Stock symbol", max_length=10)
            symbol = symbol.upper()
            
            logger.info(f"Fetching stock quote for {symbol} from Alpha Vantage")
            
            params = {
                "function": "GLOBAL_QUOTE",
                "symbol": symbol,
                "apikey": self.api_key
            }
            
            session = await self._get_session()
            
            try:
                async with session.get(self.BASE_URL, params=params, timeout=aiohttp.ClientTimeout(total=10)) as response:
                    if response.status == 429:
                        raise RateLimitError("Alpha Vantage rate limit exceeded")
                    
                    if response.status != 200:
                        raise APIError(f"Alpha Vantage API error: HTTP {response.status}")
                    
                    data = await response.json()
                    
                    # Validate response
                    if "Global Quote" not in data:
                        logger.warning(f"Invalid response from Alpha Vantage: {data}")
                        raise DataValidationError("Invalid Alpha Vantage response")
                    
                    quote = data["Global Quote"]
                    
                    # Validate quote data
                    required_fields = ["05. price", "10. change percent"]
                    if not any(field in quote for field in required_fields):
                        logger.warning(f"Missing required fields in quote: {quote}")
                        raise DataValidationError("Missing required fields in stock quote")
                    
                    return {
                        "symbol": symbol,
                        "price": float(quote.get("05. price") or 0),
                        "change": float(quote.get("09. change") or 0),
                        "change_percent": quote.get("10. change percent", "0%"),
                        "volume": int(quote.get("06. volume") or 0),
                        "timestamp": quote.get("07. latest trading day", "")
                    }
                    
            except asyncio.TimeoutError:
                raise APIError("Alpha Vantage API request timed out")
                
        except DataValidationError:
            raise
        except RateLimitError:
            raise
        except Exception as e:
            logger.error(f"Error fetching stock quote: {e}", exc_info=True)
            raise APIError(f"Failed to fetch stock quote: {e}") from e
    
    async def get_intraday(self, symbol: str, interval: str = "60min") -> Optional[Dict]:
        """Get intraday time series data."""
        try:
            symbol = validate_non_empty_string(symbol, "Stock symbol", max_length=10)
            symbol = symbol.upper()
            
            if interval not in ["1min", "5min", "15min", "30min", "60min"]:
                raise ValueError(f"Invalid interval: {interval}")
            
            logger.info(f"Fetching intraday data for {symbol} with interval {interval}")
            
            params = {
                "function": "TIME_SERIES_INTRADAY",
                "symbol": symbol,
                "interval": interval,
                "apikey": self.api_key
            }
            
            session = await self._get_session()
            
            try:
                async with session.get(self.BASE_URL, params=params, timeout=aiohttp.ClientTimeout(total=10)) as response:
                    if response.status == 429:
                        raise RateLimitError("Alpha Vantage rate limit exceeded")
                    
                    if response.status != 200:
                        raise APIError(f"Alpha Vantage API error: HTTP {response.status}")
                    
                    data = await response.json()
                    
                    time_series_key = f"Time Series ({interval})"
                    if time_series_key not in data:
                        logger.warning(f"Invalid response structure: {list(data.keys())}")
                        raise DataValidationError("Invalid intraday data response")
                    
                    return {
                        "symbol": symbol,
                        "interval": interval,
                        "data": data[time_series_key],
                        "metadata": data.get("Meta Data", {})
                    }
                    
            except asyncio.TimeoutError:
                raise APIError("Alpha Vantage API request timed out")
                
        except DataValidationError:
            raise
        except RateLimitError:
            raise
        except Exception as e:
            logger.error(f"Error fetching intraday data: {e}", exc_info=True)
            raise APIError(f"Failed to fetch intraday data: {e}") from e
    
    async def close(self):
        """Close the HTTP session."""
        if self.session:
            await self.session.close()
            logger.info("Alpha Vantage client session closed")


class FinancialDataService:
    """High-level financial data service."""
    
    def __init__(self):
        """Initialize the financial data service."""
        config = get_config()
        alpha_vantage_key = getattr(config, 'alpha_vantage_api_key', None)
        
        self.alpha_vantage = None
        if alpha_vantage_key:
            self.alpha_vantage = AlphaVantageClient(alpha_vantage_key)
            logger.info("Financial data service initialized with Alpha Vantage")
        else:
            logger.warning("Alpha Vantage API key not configured")
    
    async def get_market_data(self, symbol: str) -> Dict:
        """Get market data for a symbol."""
        if not self.alpha_vantage:
            raise APIError("Financial data sources not configured")
        
        return await self.alpha_vantage.get_stock_quote(symbol)
    
    async def close(self):
        """Close all connections."""
        if self.alpha_vantage:
            await self.alpha_vantage.close()
