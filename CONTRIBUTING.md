# Contributing to Market Research Copilot

## Getting Started

1. Fork the repository
2. Clone your fork
3. Create a feature branch: `git checkout -b feature/your-feature`
4. Make your changes
5. Run tests: `make test`
6. Commit with clear messages: `git commit -m "Add feature: ..."`
7. Push to your fork
8. Create a Pull Request

## Development Setup

```bash
make install-dev
make format
```

## Code Standards

- Follow PEP 8 style guide
- Use type hints for all functions
- Write docstrings for all modules and functions
- Maintain >80% test coverage
- Run `make lint` before committing

## Testing

```bash
# Run all tests
make test

# Run specific test file
pytest tests/test_copilot.py -v

# Run with coverage
pytest --cov=src tests/
```

## Commit Messages

- Use clear, descriptive messages
- Start with a verb: "Add", "Fix", "Update", "Refactor"
- Keep first line under 50 characters
- Add detailed description if needed

## Pull Request Process

1. Update documentation for new features
2. Add tests for new functionality
3. Ensure all tests pass
4. Request review from maintainers
5. Address review comments
6. Squash commits before merge

## Reporting Issues

- Use GitHub Issues
- Include clear description and steps to reproduce
- Add relevant environment details
- Provide code samples if applicable

## Areas for Contribution

- Enhanced market analysis capabilities
- Additional data source integrations
- Performance optimizations
- Documentation improvements
- Test coverage expansion
- MCP tool additions

## Questions?

- Check existing issues and PRs
- Read the README and API documentation
- Open a discussion issue

Thank you for contributing!
