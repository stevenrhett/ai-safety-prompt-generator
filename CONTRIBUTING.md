# Contributing to AI Safety Prompt Generator

Thank you for your interest in contributing! This document provides guidelines for contributing to this project.

## Code of Conduct

- Be respectful and inclusive
- Focus on constructive feedback
- Help others learn and grow
- Report security issues responsibly (see [SECURITY.md](SECURITY.md))

## Getting Started

### Development Setup

1. **Fork and clone the repository**
```bash
git clone https://github.com/YOUR_USERNAME/ai-safety-prompt-generator.git
cd ai-safety-prompt-generator
```

2. **Create a virtual environment**
```bash
python3 -m venv venv
source venv/bin/activate  # Linux/macOS
# venv\Scripts\activate   # Windows
```

3. **Install development dependencies**
```bash
pip install -e ".[dev]"
```

4. **Install pre-commit hooks**
```bash
pre-commit install
```

## Development Workflow

### Creating a Branch

```bash
# Create a feature branch
git checkout -b feature/your-feature-name

# Or a bug fix branch
git checkout -b fix/bug-description
```

### Making Changes

1. **Write code** following our style guidelines
2. **Add tests** for new functionality
3. **Update documentation** as needed
4. **Run tests** locally before committing

### Code Style

We follow these style guidelines:

- **PEP 8** for Python code
- **Black** for code formatting (100 char line length)
- **Type hints** for all function signatures
- **Docstrings** in Google style for all public APIs
- **Comments** for complex logic

Example:
```python
def sanitize_string(value: str, max_length: int = MAX_INPUT_LENGTH) -> str:
    """Sanitize string input to prevent injection attacks.

    Args:
        value: Input string to sanitize
        max_length: Maximum allowed length

    Returns:
        Sanitized string

    Raises:
        ValidationError: If input fails validation
    """
    # Implementation here
    pass
```

### Running Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=ai_safety_prompt_generator

# Run specific test file
pytest tests/test_ai_safety_prompt_generator.py

# Run specific test
pytest tests/test_ai_safety_prompt_generator.py::TestInputSanitization::test_sanitize_valid_string

# Run with verbose output
pytest -v

# Run only security tests
pytest -m security
```

### Linting and Formatting

```bash
# Format code with Black
black .

# Check with Ruff
ruff check .

# Fix auto-fixable issues
ruff check --fix .

# Type checking with mypy
mypy ai_safety_prompt_generator.py

# Security scanning with Bandit
bandit -r ai_safety_prompt_generator.py -c .bandit
```

### Running Pre-commit Hooks

```bash
# Run on all files
pre-commit run --all-files

# Run on staged files only
pre-commit run
```

## Pull Request Process

### Before Submitting

- [ ] All tests pass locally
- [ ] Code is formatted with Black
- [ ] Linting passes (Ruff, mypy)
- [ ] Security scan passes (Bandit)
- [ ] Test coverage is maintained (≥90%)
- [ ] Documentation is updated
- [ ] CHANGELOG.md is updated (if applicable)

### Submitting

1. **Push your branch**
```bash
git push origin feature/your-feature-name
```

2. **Create a Pull Request** on GitHub

3. **Fill out the PR template** with:
   - Description of changes
   - Related issue number (if applicable)
   - Type of change (feature, bug fix, docs, etc.)
   - Testing performed
   - Screenshots (if UI changes)

4. **Wait for review** and address feedback

### PR Title Format

Use conventional commits format:

- `feat: Add new feature`
- `fix: Fix bug in validation`
- `docs: Update README`
- `test: Add tests for sanitization`
- `refactor: Improve error handling`
- `perf: Optimize file operations`
- `ci: Update GitHub Actions workflow`
- `chore: Update dependencies`

### Review Process

1. **Automated checks** run (CI/CD pipeline)
2. **Code review** by maintainer(s)
3. **Feedback** and requested changes
4. **Approval** and merge

## Testing Guidelines

### Test Coverage

- Maintain **≥90%** code coverage
- Write tests for:
  - All new functions
  - Bug fixes (regression tests)
  - Security controls
  - Error handling
  - Edge cases

### Test Categories

Use pytest markers:

```python
@pytest.mark.security
def test_path_traversal_prevention():
    """Test that path traversal attacks are blocked."""
    pass

@pytest.mark.integration
def test_full_workflow():
    """Test complete workflow."""
    pass

@pytest.mark.slow
def test_large_file_handling():
    """Test handling of large files."""
    pass
```

### Writing Good Tests

```python
def test_function_name():
    """Clear description of what is being tested."""
    # Arrange
    input_data = "test input"

    # Act
    result = function_under_test(input_data)

    # Assert
    assert result == expected_value
```

## Documentation

### Code Documentation

- **Docstrings** for all public functions and classes
- **Type hints** for all parameters and return values
- **Comments** for complex logic
- **Examples** in docstrings when helpful

### User Documentation

- **README.md**: User-facing documentation
- **Claude.md**: Technical architecture and design
- **SECURITY.md**: Security policy and practices
- **CONTRIBUTING.md**: This file

## Security Considerations

### Security-Focused Development

- **Validate all inputs** before processing
- **Sanitize outputs** before displaying
- **Use allowlists** instead of denylists
- **Fail securely** on errors
- **Log security events** for audit

### Security Testing

- Test for **injection attacks**
- Test **path traversal** prevention
- Test **rate limiting**
- Test **error handling** doesn't leak info
- Test **file permissions** are correct

### Reporting Security Issues

See [SECURITY.md](SECURITY.md) for responsible disclosure process.

## Release Process

1. Update version in `pyproject.toml` and `ai_safety_prompt_generator.py`
2. Update `CHANGELOG.md`
3. Create git tag: `git tag -a v2.0.0 -m "Version 2.0.0"`
4. Push tag: `git push origin v2.0.0`
5. GitHub Actions builds and publishes release

## Questions?

- **Issues**: Use GitHub Issues for bug reports and feature requests
- **Discussions**: Use GitHub Discussions for questions and ideas
- **Security**: Email security contact (see [SECURITY.md](SECURITY.md))

## License

By contributing, you agree that your contributions will be licensed under the same license as the project (see [LICENSE](LICENSE) file).

---

Thank you for contributing to AI Safety Prompt Generator! 🎉
