"""Main entry point for the Market Research Copilot."""

import asyncio
import logging
from dotenv import load_dotenv

from src.copilot import MarketResearchCopilot
from src.utils.logger import setup_logger

# Load environment variables
load_dotenv()

# Setup logging
logger = setup_logger(__name__)


async def main():
    """Main entry point."""
    logger.info("Starting Market Research Copilot...")
    
    try:
        copilot = MarketResearchCopilot()
        logger.info("Copilot initialized successfully")
        
        # Example usage
        await copilot.start()
        
    except Exception as e:
        logger.error(f"Error starting copilot: {e}", exc_info=True)
        raise


def run():
    """Synchronous entry point for CLI."""
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        logger.info("Copilot stopped by user")
    except Exception as e:
        logger.error(f"Fatal error: {e}", exc_info=True)
        raise


if __name__ == "__main__":
    run()
