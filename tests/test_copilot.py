"""Test the copilot module."""

import pytest
import asyncio
from src.copilot import MarketResearchCopilot
from src.research.analyzer import MarketAnalyzer


@pytest.fixture
def copilot():
    """Fixture for copilot instance."""
    return MarketResearchCopilot()


@pytest.fixture
def analyzer():
    """Fixture for analyzer instance."""
    return MarketAnalyzer()


@pytest.mark.asyncio
async def test_market_analyzer_initialization(analyzer):
    """Test analyzer initialization."""
    assert analyzer is not None
    assert analyzer.cache == {}


@pytest.mark.asyncio
async def test_market_analysis(analyzer):
    """Test market analysis."""
    result = await analyzer.analyze("Technology")
    assert result["market"] == "Technology"
    assert "status" in result
    assert result["status"] == "analysis_pending"


@pytest.mark.asyncio
async def test_competitor_lookup(analyzer):
    """Test competitor lookup."""
    competitors = await analyzer.get_competitors("Apple")
    assert len(competitors) > 0
    assert all("name" in c for c in competitors)


@pytest.mark.asyncio
async def test_copilot_initialization(copilot):
    """Test copilot initialization."""
    assert copilot is not None
    assert copilot.config is not None
    assert copilot.analyzer is not None


def test_conversation_history(copilot):
    """Test conversation history."""
    assert copilot.conversation_history == []
