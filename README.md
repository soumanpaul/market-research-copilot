# Market Research Copilot
- An AI-powered market research assistant built with Model Context Protocol (MCP) and Python.


# Features
- 📊 Market trend analysis
- 🔍 Competitive intelligence gathering
- 📈 Data aggregation and synthesis
- 🤖 AI-powered insights generation
- 🔌 MCP integration for extensibility
- 🎯 Market opportunity scoring with size, growth, and competition signals
- 🧭 Industry-specific research templates for SaaS, fintech, healthcare, marketplaces, and consumer markets

# Project Structure
```
market-research-copilot/
├── src/                      # Main application code
│   ├── __init__.py
│   ├── main.py              # Entry point
│   ├── copilot.py           # Copilot core logic
│   ├── research/            # Research modules
│   │   ├── analyzer.py
│   │   ├── scraper.py
│   │   └── data_processor.py
│   ├── models/              # Data models
│   │   ├── research.py
│   │   └── market.py
│   └── utils/               # Utilities
│       ├── logger.py
│       └── config.py
├── mcp/                     # MCP server implementation
│   ├── __init__.py
│   ├── server.py            # MCP server entry point
│   ├── tools.py             # MCP tool definitions
│   └── resources.py         # MCP resource handlers
├── config/                  # Configuration files
│   ├── settings.py
│   └── constants.py
├── data/                    # Data directory
│   ├── cache/
│   └── samples/
├── tests/                   # Unit tests
├── pyproject.toml          # Python project config
├── requirements.txt        # Python dependencies
├── .env.example            # Environment variables template
└── README.md              # This file
```

## Installation

### Prerequisites
- Python 3.10+
- pip or poetry

### Setup

1. Clone the repository:
```bash
cd /Users/soumanpaul/Desktop/Desk/projects/2025/genai/market-research-copilot
```

2. Create a virtual environment:
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Configure environment:
```bash
cp .env.example .env
# Edit .env with your configuration
```

## Usage

### Run the Copilot
```bash
python -m src.main
```

### Run MCP Server
```bash
python -m mcp.server
```

## MCP Integration
- The Market Research Copilot exposes tools and resources via MCP:

### Tools
- `analyze_market` - Analyze market trends and data
- `gather_competitors` - Gather competitive intelligence
- `synthesize_insights` - Generate AI-powered insights
- `get_industry_template` - Generate industry-specific research plans
- `score_market_opportunity` - Score market attractiveness and return drivers, risks, and recommendations

### Resources
- `market_data` - Access aggregated market data
- `research_reports` - Access generated research reports

## Configuration

Create a `.env` file based on `.env.example`:

```env
ANTHROPIC_API_KEY=your_api_key_here
LOG_LEVEL=INFO
DATA_CACHE_DIR=./data/cache
```

## Development

### Install dev dependencies:
```bash
pip install -e ".[dev]"
```

### Run tests:
```bash
pytest tests/
```

### Format code:
```bash
black src/ mcp/
```

### Lint:
```bash
ruff check src/ mcp/
```

## Architecture

The project follows a modular architecture:

1. **Copilot Core** - Main orchestration logic
2. **Research Module** - Market research capabilities
3. **MCP Server** - Protocol implementation
4. **Data Layer** - Caching and storage
5. **AI Integration** - LLM integration (Anthropic)

## API Reference

See [API.md](./docs/API.md) for detailed API documentation.

## Contributing

1. Create a feature branch
2. Make your changes
3. Run tests and linting
4. Submit a pull request

## License

MIT License - see LICENSE file for details

## Support

For issues and questions, please open an issue on GitHub.
# market-research-copilot
