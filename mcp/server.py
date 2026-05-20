"""MCP Server implementation for Market Research Copilot."""

import asyncio
import logging

from mcp.server import Server
from mcp.types import Resource

from src.copilot import MarketResearchCopilot
from src.utils.logger import get_logger
from src.utils.config import get_config

logger = get_logger(__name__)


class MarketResearchMCPServer:
    """MCP server for market research copilot."""
    
    def __init__(self):
        """Initialize the MCP server."""
        self.config = get_config()
        self.copilot = MarketResearchCopilot()
        self.server = Server("market-research-copilot")
        
        # Register tools
        self._register_tools()
        
        # Register resources
        self._register_resources()
    
    def _register_tools(self) -> None:
        """Register MCP tools."""
        
        @self.server.call_tool()
        async def analyze_market(market: str) -> str:
            """Analyze market trends and data."""
            logger.info(f"Tool called: analyze_market({market})")
            try:
                result = await self.copilot.analyze_market(market)
                return str(result)
            except Exception as e:
                logger.error(f"Error analyzing market: {e}")
                return f"Error: {str(e)}"
        
        @self.server.call_tool()
        async def get_competitors(company: str) -> str:
            """Gather competitive intelligence."""
            logger.info(f"Tool called: get_competitors({company})")
            try:
                result = await self.copilot.get_competitor_info(company)
                return str(result)
            except Exception as e:
                logger.error(f"Error getting competitors: {e}")
                return f"Error: {str(e)}"
        
        @self.server.call_tool()
        async def synthesize_insights(query: str) -> str:
            """Generate AI-powered insights."""
            logger.info(f"Tool called: synthesize_insights({query})")
            try:
                response = await self.copilot.process_query(
                    query,
                    "Generate market insights based on the provided information."
                )
                return response
            except Exception as e:
                logger.error(f"Error synthesizing insights: {e}")
                return f"Error: {str(e)}"

        @self.server.call_tool()
        async def get_industry_template(industry: str) -> str:
            """Generate an industry-specific research template."""
            logger.info(f"Tool called: get_industry_template({industry})")
            try:
                result = await self.copilot.get_industry_template(industry)
                return str(result)
            except Exception as e:
                logger.error(f"Error generating industry template: {e}")
                return f"Error: {str(e)}"

        @self.server.call_tool()
        async def score_market_opportunity(
            market: str,
            market_size: float,
            growth_rate: float,
            competition_level: str,
        ) -> str:
            """Score market attractiveness."""
            logger.info(f"Tool called: score_market_opportunity({market})")
            try:
                result = await self.copilot.score_market_opportunity(
                    market,
                    market_size,
                    growth_rate,
                    competition_level,
                )
                return str(result)
            except Exception as e:
                logger.error(f"Error scoring market opportunity: {e}")
                return f"Error: {str(e)}"
    
    def _register_resources(self) -> None:
        """Register MCP resources."""
        
        @self.server.list_resources()
        async def list_resources() -> list[Resource]:
            """List available resources."""
            return [
                Resource(
                    uri="market://data",
                    name="Market Data",
                    mimeType="application/json"
                ),
                Resource(
                    uri="market://reports",
                    name="Research Reports",
                    mimeType="application/json"
                )
            ]
        
        @self.server.read_resource()
        async def read_resource(uri: str) -> str:
            """Read resource content."""
            logger.info(f"Reading resource: {uri}")
            
            if uri == "market://data":
                return '{"status": "ready", "data": []}'
            elif uri == "market://reports":
                return '{"status": "ready", "reports": []}'
            else:
                return '{"error": "Resource not found"}'
    
    async def start(self) -> None:
        """Start the MCP server."""
        logger.info(f"Starting MCP server on {self.config.mcp_host}:{self.config.mcp_port}")
        
        try:
            async with self.server:
                logger.info("MCP server started successfully")
                await asyncio.Event().wait()
        except Exception as e:
            logger.error(f"Error starting MCP server: {e}")
            raise


def main():
    """Main entry point for MCP server."""
    logging.basicConfig(level=logging.INFO)
    
    try:
        server = MarketResearchMCPServer()
        asyncio.run(server.start())
    except KeyboardInterrupt:
        logger.info("MCP server stopped by user")
    except Exception as e:
        logger.error(f"Fatal error: {e}", exc_info=True)
        raise


if __name__ == "__main__":
    main()
