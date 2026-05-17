"""Quick start guide for Market Research Copilot."""

# Market Research Copilot - Quick Start Guide

## 1. Installation

```bash
cd /Users/soumanpaul/Desktop/Desk/projects/2025/genai/market-research-copilot

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

## 2. Configuration

```bash
# Create .env file
cp .env.example .env

# Edit .env and add your Anthropic API key
# ANTHROPIC_API_KEY=sk-...
```

## 3. Run the Copilot

```bash
# Interactive mode
python -m src.main

# Or use the Makefile
make run
```

## 4. Run MCP Server

```bash
# In another terminal
make mcp-server

# Server runs on localhost:8000 by default
```

## 5. Development

```bash
# Install dev dependencies
make install-dev

# Run tests
make test

# Format code
make format

# Lint code
make lint
```

## 6. Project Structure

- `src/` - Main application code
- `mcp/` - MCP server implementation
- `config/` - Configuration files
- `data/` - Data directory for caching
- `tests/` - Unit tests
- `docs/` - Documentation

## 7. Key Files

- `src/copilot.py` - Core copilot logic
- `src/research/analyzer.py` - Market analysis engine
- `mcp/server.py` - MCP server
- `src/models/research.py` - Data models
- `src/utils/config.py` - Configuration management

## 8. Next Steps

1. Add your Anthropic API key to `.env`
2. Explore the interactive copilot: `make run`
3. Check the [API documentation](docs/API.md)
4. Run the test suite: `make test`
5. Start customizing for your market research needs

## 9. Troubleshooting

### Import errors
```bash
export PYTHONPATH="${PYTHONPATH}:$(pwd)"
```

### Virtual environment not activating
```bash
source venv/bin/activate  # macOS/Linux
```

### API key not working
- Verify your key in `.env`
- Check Anthropic API dashboard for active keys
- Ensure no extra spaces in the key value

## 10. Usage Examples

### Interactive Mode
```bash
python -m src.main

# Enter queries like:
# "Analyze the AI chip market"
# "Compare OpenAI and Anthropic"
# "What are SaaS growth trends?"
```

### Python API
```python
import asyncio
from src.copilot import MarketResearchCopilot

async def main():
    copilot = MarketResearchCopilot()
    result = await copilot.analyze_market("SaaS")
    print(result)

asyncio.run(main())
```

## Support

- See README.md for full documentation
- Check docs/API.md for API reference
- Review tests/ for usage examples
