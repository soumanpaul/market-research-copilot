"""Test the copilot module."""

import pytest
from src.copilot import MarketResearchCopilot
from src.research.analyzer import MarketAnalyzer
from src.utils.config import reset_config
from src.utils.exceptions import AnalysisError
from mcp.tools import get_tool_by_name


@pytest.fixture
def copilot(monkeypatch):
    """Fixture for copilot instance."""
    monkeypatch.setenv("ANTHROPIC_API_KEY", "test-key")
    reset_config()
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
async def test_industry_template_generation(analyzer):
    """Test industry-specific research template generation."""
    template = await analyzer.get_industry_template("Software as a Service")

    assert template["industry"] == "SaaS"
    assert "Net revenue retention" in template["metrics"]
    assert "Pricing and packaging" in template["analysis_sections"]
    assert template["recommended_workflow"]


@pytest.mark.asyncio
async def test_industry_template_rejects_unknown_industry(analyzer):
    """Test industry template input validation."""
    with pytest.raises(AnalysisError):
        await analyzer.get_industry_template("Aerospace")


@pytest.mark.asyncio
async def test_market_opportunity_scoring(analyzer):
    """Test market opportunity scoring."""
    result = await analyzer.score_market_opportunity(
        market="AI Safety",
        market_size=2_000_000_000,
        growth_rate=25,
        competition_level="medium",
    )

    assert result["market"] == "AI Safety"
    assert result["score"] == 78.5
    assert result["rating"] == "strong"
    assert result["inputs"]["competition_level"] == "medium"
    assert "component_scores" in result
    assert "Large addressable market" in result["drivers"]
    assert result["recommendation"]


@pytest.mark.asyncio
async def test_market_opportunity_scoring_rejects_invalid_competition(analyzer):
    """Test opportunity scoring input validation."""
    with pytest.raises(AnalysisError):
        await analyzer.score_market_opportunity(
            market="AI Safety",
            market_size=2_000_000_000,
            growth_rate=25,
            competition_level="crowded",
        )


@pytest.mark.asyncio
async def test_copilot_initialization(copilot):
    """Test copilot initialization."""
    assert copilot is not None
    assert copilot.config is not None
    assert copilot.analyzer is not None


def test_conversation_history(copilot):
    """Test conversation history."""
    assert copilot.conversation_history == []


def test_market_opportunity_mcp_tool_registered():
    """Test opportunity scoring MCP tool metadata."""
    tool = get_tool_by_name("score_market_opportunity")

    assert tool["description"]
    assert tool["inputSchema"]["required"] == [
        "market",
        "market_size",
        "growth_rate",
        "competition_level",
    ]


def test_industry_template_mcp_tool_registered():
    """Test industry template MCP tool metadata."""
    tool = get_tool_by_name("get_industry_template")

    assert tool["description"]
    assert tool["inputSchema"]["required"] == ["industry"]
