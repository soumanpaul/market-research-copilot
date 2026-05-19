#!/usr/bin/env python3
"""Example usage of Market Research Copilot."""

import asyncio
import logging
from src.copilot import MarketResearchCopilot
from src.research.analyzer import MarketAnalyzer
from src.models.research import MarketData, CompetitorData

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


async def example_1_basic_analysis():
    """Example 1: Basic market analysis."""
    print("\n" + "="*60)
    print("Example 1: Basic Market Analysis")
    print("="*60)
    
    copilot = MarketResearchCopilot()
    
    # Analyze a market
    market_analysis = await copilot.analyze_market("AI Safety")
    logger.info(f"Market Analysis Result: {market_analysis}")


async def example_2_competitor_research():
    """Example 2: Competitor research."""
    print("\n" + "="*60)
    print("Example 2: Competitor Research")
    print("="*60)
    
    copilot = MarketResearchCopilot()
    
    # Get competitor info
    competitors = await copilot.get_competitor_info("Anthropic")
    logger.info(f"Competitors: {competitors}")


async def example_3_direct_analyzer():
    """Example 3: Using analyzer directly."""
    print("\n" + "="*60)
    print("Example 3: Direct Analyzer Usage")
    print("="*60)
    
    analyzer = MarketAnalyzer()
    
    # Analyze multiple markets
    markets = ["SaaS", "Fintech", "Blockchain"]
    for market in markets:
        result = await analyzer.analyze(market)
        logger.info(f"Analysis for {market}: {result}")


async def example_4_data_models():
    """Example 4: Working with data models."""
    print("\n" + "="*60)
    print("Example 4: Data Models")
    print("="*60)
    
    # Create market data
    market = MarketData(
        name="AI Safety",
        description="Emerging market for AI safety solutions",
        size=1000000000,  # $1B
        growth_rate=45.0  # 45%
    )
    logger.info(f"Market: {market}")
    
    # Create competitor data
    competitor = CompetitorData(
        name="Anthropic",
        market_share=15.0,
        products=["Claude API", "Constitutional AI"],
        strengths=["Research focus", "Safety emphasis"],
        weaknesses=["Limited enterprise sales"]
    )
    logger.info(f"Competitor: {competitor}")


async def example_5_conversation():
    """Example 5: Multi-turn conversation."""
    print("\n" + "="*60)
    print("Example 5: Multi-turn Conversation (Non-interactive)")
    print("="*60)
    
    copilot = MarketResearchCopilot()
    
    # Simulate a conversation
    queries = [
        "What is the current size of the AI market?",
        "What are the main players?",
        "What are the growth opportunities?"
    ]
    
    system_prompt = "You are a market research expert. Answer concisely."
    
    for query in queries:
        logger.info(f"\nUser: {query}")
        response = await copilot.process_query(query, system_prompt)
        logger.info(f"Assistant: {response[:200]}...")  # Truncate for readability


async def example_6_opportunity_scoring():
    """Example 6: Market opportunity scoring."""
    print("\n" + "="*60)
    print("Example 6: Market Opportunity Scoring")
    print("="*60)

    analyzer = MarketAnalyzer()
    score = await analyzer.score_market_opportunity(
        market="AI Safety",
        market_size=2_000_000_000,
        growth_rate=25,
        competition_level="medium",
    )
    logger.info(f"Opportunity Score: {score}")


async def main():
    """Run all examples."""
    print("\n🚀 Market Research Copilot - Usage Examples\n")
    
    try:
        await example_1_basic_analysis()
        await example_2_competitor_research()
        await example_3_direct_analyzer()
        await example_4_data_models()
        await example_5_conversation()
        await example_6_opportunity_scoring()
        
        print("\n" + "="*60)
        print("✅ All examples completed!")
        print("="*60 + "\n")
        
    except Exception as e:
        logger.error(f"Error running examples: {e}", exc_info=True)


if __name__ == "__main__":
    asyncio.run(main())
