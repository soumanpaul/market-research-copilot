# Development Notes

## Architecture Overview

The Market Research Copilot is built with a modular architecture:

1. **Core Copilot Engine** (`src/copilot.py`)
   - Manages conversation state
   - Orchestrates research tasks
   - Interfaces with Anthropic Claude API

2. **Research Module** (`src/research/`)
   - `analyzer.py` - Market analysis engine
   - `scraper.py` - Data collection from web sources
   - `data_processor.py` - Data transformation and normalization

3. **MCP Server** (`mcp/server.py`)
   - Implements Model Context Protocol
   - Exposes tools and resources
   - Handles async operations

4. **Data Models** (`src/models/research.py`)
   - Type-safe data structures
   - Market, competitor, and report models

5. **Utilities** (`src/utils/`)
   - Configuration management
   - Logging setup
   - Helper functions

## Development Workflow

### Adding a New Tool

1. Define the tool in `mcp/tools.py`
2. Implement the handler in `mcp/server.py`
3. Add corresponding method in `src/copilot.py`
4. Write tests in `tests/`

### Adding a New Data Source

1. Create a method in `src/research/scraper.py`
2. Add data normalization in `src/research/data_processor.py`
3. Update `MarketAnalyzer` if needed
4. Add integration tests

### Adding a New Feature

1. Create feature branch: `git checkout -b feature/name`
2. Implement in appropriate module
3. Add tests with >80% coverage
4. Update documentation
5. Create pull request

## Common Tasks

### Running in Debug Mode

```bash
export DEBUG=True
export LOG_LEVEL=DEBUG
make run
```

### Testing with Coverage

```bash
pytest --cov=src --cov-report=html tests/
```

### Profiling Performance

```python
import cProfile
import pstats

profiler = cProfile.Profile()
profiler.enable()
# ... code to profile ...
profiler.disable()
stats = pstats.Stats(profiler)
stats.sort_stats('cumulative')
stats.print_stats(10)
```

## Known Limitations

1. Market data is cached for `DATA_RETENTION_DAYS`
2. Concurrent requests are limited by system resources
3. LLM responses depend on API latency
4. No persistent database (yet)

## Future Improvements

- [ ] Add persistent database (PostgreSQL)
- [ ] Implement advanced caching strategies
- [ ] Add more data sources
- [ ] Build web dashboard
- [ ] Add scheduled background jobs
- [ ] Implement user authentication
- [ ] Add batch processing capabilities
- [ ] Enhance error handling and retries

## Performance Considerations

- Async/await for non-blocking I/O
- Caching to reduce API calls
- Connection pooling for databases
- Rate limiting awareness
- Memory-efficient data structures

## Security

- API keys in environment variables (not in code)
- Input validation for all user queries
- Safe data handling for sensitive information
- CORS configuration for web interfaces
- Rate limiting to prevent abuse

## Testing Strategy

- Unit tests for individual components
- Integration tests for workflows
- Mock external API calls
- Test data in `tests/fixtures/`
- Continuous testing in CI/CD

## Deployment

- Containerization with Docker (future)
- Environment-specific configurations
- Health checks and monitoring
- Graceful shutdown handling
- Log aggregation setup

## Debugging Tips

1. Use `LOG_LEVEL=DEBUG` for verbose logging
2. Check `.env` configuration
3. Verify API key is valid
4. Use Python debugger: `pdb.set_trace()`
5. Check MCP server logs if using MCP

## Questions/Issues

- Check existing GitHub issues
- Review code comments
- Consult team members
- Update this document with findings
