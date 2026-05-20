"""API Documentation for Market Research Copilot."""

# Market Research Copilot - API Reference

## Overview

The Market Research Copilot provides a comprehensive API for market analysis, competitive intelligence, and insights generation through both HTTP/MCP interfaces and Python SDK.

## Core Components

### 1. Copilot API

#### `MarketResearchCopilot`

Main entry point for the copilot functionality.

```python
from src.copilot import MarketResearchCopilot

copilot = MarketResearchCopilot()
```

##### Methods

**`async process_query(query: str, system_prompt: str) -> str`**

Process a natural language query and get insights.

- **Parameters:**
  - `query` (str): User's research query
  - `system_prompt` (str): System context for the AI

- **Returns:** Insight response string

- **Example:**
```python
response = await copilot.process_query(
    "What is the market size for AI chips?",
    "You are a market research expert."
)
```

**`async analyze_market(market: str) -> dict`**

Analyze a specific market.

- **Parameters:**
  - `market` (str): Market name to analyze

- **Returns:** Market analysis dictionary with trends and data

- **Example:**
```python
analysis = await copilot.analyze_market("SaaS")
```

**`async get_competitor_info(company: str) -> dict`**

Get competitive intelligence.

- **Parameters:**
  - `company` (str): Company or market to research

- **Returns:** Competitor information

- **Example:**
```python
competitors = await copilot.get_competitor_info("OpenAI")
```

**`async score_market_opportunity(market: str, market_size: float, growth_rate: float, competition_level: str) -> dict`**

Score a market opportunity using addressable market size, annual growth rate, and competitive intensity.

- **Parameters:**
  - `market` (str): Market or segment name
  - `market_size` (float): Estimated annual addressable market size in USD
  - `growth_rate` (float): Expected annual growth rate percentage
  - `competition_level` (str): One of `low`, `medium`, or `high`

- **Returns:** Opportunity score, rating, component scores, drivers, risks, and recommendation

- **Example:**
```python
score = await copilot.score_market_opportunity(
    "AI Safety",
    market_size=2_000_000_000,
    growth_rate=25,
    competition_level="medium"
)
```

**`async get_industry_template(industry: str) -> dict`**

Generate an industry-specific research template.

- **Parameters:**
  - `industry` (str): Industry name or supported alias. Supported templates include `SaaS`, `fintech`, `healthcare`, `marketplace`, and `consumer`.

- **Returns:** Template with research questions, metrics, data sources, analysis sections, and workflow steps

- **Example:**
```python
template = await copilot.get_industry_template("SaaS")
```

### 2. Market Analyzer

#### `MarketAnalyzer`

Core analysis engine for market research.

```python
from src.research.analyzer import MarketAnalyzer

analyzer = MarketAnalyzer()
```

##### Methods

**`async analyze(market: str) -> dict`**

Analyze market trends and characteristics.

**`async get_competitors(company: str) -> List[dict]`**

Retrieve competitor information.

**`async synthesize_insights(data: List[dict]) -> str`**

Generate insights from market data.

**`async score_market_opportunity(market: str, market_size: float, growth_rate: float, competition_level: str) -> dict`**

Score market attractiveness from core market signals.

**`async get_industry_template(industry: str) -> dict`**

Return a structured market research template for a supported industry.

### 3. Data Models

#### `MarketData`

```python
from src.models.research import MarketData

market = MarketData(
    name="SaaS",
    description="Software as a Service",
    size=500000000000,  # $500B
    growth_rate=15.5  # 15.5%
)
```

#### `CompetitorData`

```python
from src.models.research import CompetitorData

competitor = CompetitorData(
    name="OpenAI",
    market_share=25.0,
    products=["ChatGPT", "GPT-4"],
    strengths=["Best-in-class models"],
    weaknesses=["Closed API"]
)
```

#### `ResearchReport`

```python
from src.models.research import ResearchReport

report = ResearchReport(
    title="AI Market Analysis 2024",
    market="AI",
    summary="The AI market continues to grow...",
    competitors=[competitor1, competitor2]
)
```

## MCP Tools

### Available Tools

#### `analyze_market`

Analyze market trends and data via MCP.

**Parameters:**
- `market` (string): Market name

**Returns:** Market analysis results

#### `get_competitors`

Gather competitive intelligence via MCP.

**Parameters:**
- `company` (string): Company or market name

**Returns:** Competitor information

#### `synthesize_insights`

Generate AI-powered insights via MCP.

**Parameters:**
- `query` (string): Research query

**Returns:** Generated insights

#### `get_industry_template`

Generate an industry-specific market research template via MCP.

**Parameters:**
- `industry` (string): Industry template to build

**Returns:** Research questions, metrics, data sources, analysis sections, and workflow steps

#### `score_market_opportunity`

Score market attractiveness via MCP.

**Parameters:**
- `market` (string): Market or segment name
- `market_size` (number): Estimated annual addressable market size in USD
- `growth_rate` (number): Expected annual growth rate percentage
- `competition_level` (string): One of `low`, `medium`, or `high`

**Returns:** Opportunity score with drivers, risks, and recommendation

## Configuration

### Environment Variables

```env
ANTHROPIC_API_KEY=your_key_here
MCP_HOST=localhost
MCP_PORT=8000
LOG_LEVEL=INFO
ENABLE_CACHING=True
```

### Python Configuration

```python
from src.utils.config import get_config

config = get_config()
print(config.anthropic_api_key)
print(config.mcp_port)
```

## Error Handling

All API methods raise standard Python exceptions. Wrap calls in try-except:

```python
try:
    result = await copilot.analyze_market("Tech")
except Exception as e:
    print(f"Error: {e}")
```

## Rate Limiting

- API calls are rate-limited based on Anthropic's limits
- Implement exponential backoff for retries
- Cache results to minimize redundant calls

## Examples

### Example 1: Full Market Analysis Workflow

```python
import asyncio
from src.copilot import MarketResearchCopilot

async def main():
    copilot = MarketResearchCopilot()
    
    # Analyze market
    market_analysis = await copilot.analyze_market("AI Safety")
    print(f"Market: {market_analysis}")
    
    # Get competitors
    competitors = await copilot.get_competitor_info("Anthropic")
    print(f"Competitors: {competitors}")

    # Score opportunity
    opportunity = await copilot.score_market_opportunity(
        "AI Safety",
        market_size=2_000_000_000,
        growth_rate=25,
        competition_level="medium"
    )
    print(f"Opportunity: {opportunity}")
    
    # Generate insights
    insights = await copilot.process_query(
        "What are key growth drivers in AI Safety?",
        "Provide market insights"
    )
    print(f"Insights: {insights}")

asyncio.run(main())
```

### Example 2: Using the Analyzer Directly

```python
from src.research.analyzer import MarketAnalyzer

analyzer = MarketAnalyzer()

# Analyze a market
market_data = await analyzer.analyze("Fintech")
insights = await analyzer.synthesize_insights([market_data])
print(insights)
```

## Limitations

- Response time depends on LLM API latency (typically 2-10 seconds)
- Market data freshness is limited to configured retention period
- Concurrent requests are limited by system resources

## Support

For issues or questions, refer to README.md or open an issue in the repository.
