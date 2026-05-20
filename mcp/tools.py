"""MCP tool definitions for market research."""

from typing import Any, Dict, List

# Tool definitions following MCP specification
MARKET_RESEARCH_TOOLS = [
    {
        "name": "analyze_market",
        "description": "Analyze market trends and generate insights",
        "inputSchema": {
            "type": "object",
            "properties": {
                "market": {
                    "type": "string",
                    "description": "Market name or industry to analyze"
                }
            },
            "required": ["market"]
        }
    },
    {
        "name": "get_competitors",
        "description": "Gather competitive intelligence",
        "inputSchema": {
            "type": "object",
            "properties": {
                "company": {
                    "type": "string",
                    "description": "Company or market to research"
                }
            },
            "required": ["company"]
        }
    },
    {
        "name": "synthesize_insights",
        "description": "Generate AI-powered insights from research data",
        "inputSchema": {
            "type": "object",
            "properties": {
                "query": {
                    "type": "string",
                    "description": "Research query or topic"
                }
            },
            "required": ["query"]
        }
    },
    {
        "name": "get_industry_template",
        "description": "Generate an industry-specific market research template",
        "inputSchema": {
            "type": "object",
            "properties": {
                "industry": {
                    "type": "string",
                    "description": (
                        "Industry template to build, such as SaaS, fintech, "
                        "healthcare, marketplace, or consumer"
                    )
                }
            },
            "required": ["industry"]
        }
    },
    {
        "name": "score_market_opportunity",
        "description": "Score market attractiveness from size, growth, and competition level",
        "inputSchema": {
            "type": "object",
            "properties": {
                "market": {
                    "type": "string",
                    "description": "Market name or segment to score"
                },
                "market_size": {
                    "type": "number",
                    "description": "Estimated annual addressable market size in USD"
                },
                "growth_rate": {
                    "type": "number",
                    "description": "Expected annual growth rate percentage"
                },
                "competition_level": {
                    "type": "string",
                    "enum": ["low", "medium", "high"],
                    "description": "Current competitive intensity"
                }
            },
            "required": ["market", "market_size", "growth_rate", "competition_level"]
        }
    }
]


def get_tool_by_name(name: str) -> Dict[str, Any]:
    """Get tool definition by name."""
    for tool in MARKET_RESEARCH_TOOLS:
        if tool["name"] == name:
            return tool
    raise ValueError(f"Tool {name} not found")


def list_tools() -> List[Dict[str, Any]]:
    """List all available tools."""
    return MARKET_RESEARCH_TOOLS
