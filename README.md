# AI Safety & Privacy Reviewer Prompt Generator

[![CI/CD Pipeline](https://github.com/stevenrhett/ai-safety-prompt-generator/actions/workflows/ci.yml/badge.svg)](https://github.com/stevenrhett/ai-safety-prompt-generator/actions)
[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Code style: black](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)
[![Security: bandit](https://img.shields.io/badge/security-bandit-yellow.svg)](https://github.com/PyCQA/bandit)

[![Demo Video](https://cdn.loom.com/sessions/thumbnails/e170a8db26004664a87d7fd4faa32a5b-4a2c58aa2e2028e6-full-play.gif)](https://www.loom.com/share/e170a8db26004664a87d7fd4faa32a5b)

Watch the full demo video [here](https://www.loom.com/share/e170a8db26004664a87d7fd4faa32a5b).

---

## Overview

A **production-ready** Python terminal application that generates custom AI safety and privacy reviewer prompts.

This tool aligns with:
- **NIST AI RMF** (Risk Management Framework)
- **OWASP LLM Top-10** (LLM Security Risks)
- **HIPAA** (Data Minimization Principles)

**Version 2.0** introduces enterprise-grade security, comprehensive testing, and production best practices for 2025.

---

## Features

### Core Functionality
- ✅ Interactive and command-line modes
- ✅ Customizable prompt generation
- ✅ File saving with multiple format support (.txt, .md, .json, .yaml)
- ✅ Clear error messages and graceful handling
- ✅ Ctrl+C interrupt support

### Security Features (v2.0)
- 🔒 **Input Validation**: Comprehensive sanitization prevents injection attacks
- 🔒 **Path Traversal Prevention**: Blocks directory traversal attacks
- 🔒 **Rate Limiting**: Prevents resource exhaustion (10 ops/min)
- 🔒 **Secure File Operations**: Atomic writes with 0o600 permissions
- 🔒 **Audit Logging**: Complete audit trail for compliance
- 🔒 **No External Dependencies**: Minimizes supply chain attacks

### Data Management
- 📊 **Structured Logging**: JSON-formatted audit logs
- 📊 **Configuration Management**: YAML config with env var override
- 📊 **Environment Variables**: AISAFETY_LOG_LEVEL, AISAFETY_LOG_FILE
- 📊 **No PII Storage**: Privacy-by-design architecture

### Code Quality
- ✨ **Type Hints**: Full type annotation coverage
- ✨ **90%+ Test Coverage**: Comprehensive test suite
- ✨ **Security Scanning**: Bandit, Safety, Ruff security checks
- ✨ **CI/CD Pipeline**: Automated testing and security scanning
- ✨ **Pre-commit Hooks**: Automated code quality checks

---

## Installation

### Quick Start

```bash
# Clone repository
git clone https://github.com/stevenrhett/ai-safety-prompt-generator.git
cd ai-safety-prompt-generator

# Create virtual environment (recommended)
python3 -m venv venv
source venv/bin/activate          # macOS/Linux
# venv\Scripts\activate           # Windows

# Install package
pip install -e .
```

### Development Installation

```bash
# Install with development dependencies
pip install -e ".[dev]"

# Install pre-commit hooks
pre-commit install
```

### Requirements

- **Python**: 3.9 or higher
- **OS**: Linux, macOS, Windows
- **Dependencies**: None (standard library only)

---

## Usage

### Interactive Mode

```bash
python ai_safety_prompt_generator.py
```

You'll be prompted for:
1. Country/Region (e.g., US, GB, CA)
2. Context (e.g., "Healthcare chatbot")
3. Data Types (e.g., "PII, PHI")
4. Sharing Level (private, internal team, public web)
5. Risk Tolerance (low, med, high)

### Command-Line Mode

```bash
python ai_safety_prompt_generator.py \
  --country US \
  --context "Healthcare chatbot" \
  --data-types "PII,PHI" \
  --sharing "private" \
  --risk-tolerance low
```

### Advanced Options

```bash
# Custom log level
python ai_safety_prompt_generator.py --log-level DEBUG

# Custom log file
python ai_safety_prompt_generator.py --log-file /path/to/audit.log

# Custom config file
python ai_safety_prompt_generator.py --config /path/to/config.yaml

# Show version
python ai_safety_prompt_generator.py --version

# Show help
python ai_safety_prompt_generator.py --help
```

### Environment Variables

```bash
# Set log level
export AISAFETY_LOG_LEVEL=DEBUG

# Set log file path
export AISAFETY_LOG_FILE=/secure/path/audit.log

# Set config file path
export AISAFETY_CONFIG_FILE=/path/to/config.yaml

# Run application
python ai_safety_prompt_generator.py
```

### Make Executable (macOS/Linux)

```bash
# Make executable
chmod +x ai_safety_prompt_generator.py

# Run directly
./ai_safety_prompt_generator.py

# Create alias (add to ~/.bashrc or ~/.zshrc)
alias aisafety='python /path/to/ai_safety_prompt_generator.py'
aisafety --help
```

---

## Configuration

### Config File

Copy the example configuration:

```bash
cp config.example.yaml config.yaml
chmod 600 config.yaml  # Secure permissions
```

Edit `config.yaml` to customize:

```yaml
logging:
  level: INFO
  file: ai_safety_audit.log

security:
  max_input_length: 500
  max_file_size: 10485760  # 10 MB

defaults:
  country: US
  context: Healthcare chatbot
  risk_tolerance: low
```

---

## Command-Line Options

| Option | Description | Default | Example |
|--------|-------------|---------|---------|
| `--country` | Country/region code (2-3 letters) | US | `--country GB` |
| `--context` | Prompt context description | Healthcare chatbot | `--context "Financial advisor"` |
| `--data-types` | Data types (comma-separated) | PII, PHI | `--data-types "PII,financial"` |
| `--sharing` | Sharing scope | internal team | `--sharing private` |
| `--risk-tolerance` | Risk tolerance level | low | `--risk-tolerance med` |
| `--config` | Config file path | config.yaml | `--config custom.yaml` |
| `--log-level` | Logging level | INFO | `--log-level DEBUG` |
| `--log-file` | Log file path | ai_safety_audit.log | `--log-file /tmp/audit.log` |
| `--version` | Show version and exit | - | `--version` |
| `--help` | Show help message | - | `--help` |

### Valid Options

- **Sharing**: `private`, `internal team`, `public web`
- **Risk Tolerance**: `low`, `med` (or `medium`), `high`
- **Log Level**: `DEBUG`, `INFO`, `WARNING`, `ERROR`, `CRITICAL`
- **File Extensions**: `.txt`, `.md`, `.json`, `.yaml`

---

## Example Output

The generated prompt includes:

1. **Pre-check Report**: Identifies sensitive data and OWASP risks
2. **Risk Scoring**: Severity × Likelihood matrix
3. **Redaction Recommendations**: Safe placeholder suggestions
4. **Safety Controls**: 5 tailored guardrails
5. **Final Review**: Clean version with checklist and ship/no-ship decision

---

## Security

### Security Features

- ✅ Input validation and sanitization
- ✅ Path traversal prevention
- ✅ Rate limiting (10 file ops/min)
- ✅ Secure file permissions (0o600)
- ✅ Audit logging for compliance
- ✅ No external dependencies
- ✅ No network operations
- ✅ No PII storage

### Security Best Practices

```bash
# Review code before running
less ai_safety_prompt_generator.py

# Run with minimal privileges
python ai_safety_prompt_generator.py

# Review audit logs regularly
tail -f ai_safety_audit.log

# Keep permissions secure
chmod 600 config.yaml
chmod 600 ai_safety_audit.log
```

See [SECURITY.md](SECURITY.md) for full security policy and responsible disclosure process.

---

## Testing

### Run Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=ai_safety_prompt_generator --cov-report=term-missing

# Run specific test categories
pytest -m security  # Security tests only
pytest -m integration  # Integration tests only

# Run with verbose output
pytest -v
```

### Test Coverage

Current test coverage: **90%+**

Coverage includes:
- Input validation and sanitization
- Security controls (injection, traversal)
- Rate limiting
- File operations
- Error handling
- Integration tests

---

## Development

### Setup Development Environment

```bash
# Install development dependencies
pip install -e ".[dev]"

# Install pre-commit hooks
pre-commit install
```

### Code Quality Tools

```bash
# Format code
black .

# Lint code
ruff check .

# Type checking
mypy ai_safety_prompt_generator.py

# Security scanning
bandit -r ai_safety_prompt_generator.py -c .bandit

# Run all pre-commit hooks
pre-commit run --all-files
```

### CI/CD Pipeline

Every commit runs:
- ✅ Linting (Ruff, Black)
- ✅ Type checking (mypy)
- ✅ Security scanning (Bandit, Safety)
- ✅ Unit tests (pytest)
- ✅ Integration tests
- ✅ Coverage reporting

See [.github/workflows/ci.yml](.github/workflows/ci.yml) for details.

---

## File Structure

```
ai-safety-prompt-generator/
├── ai_safety_prompt_generator.py  # Main application
├── pyproject.toml                 # Package configuration
├── setup.py                       # Setup script
├── requirements.txt               # Dependencies (none)
├── config.example.yaml            # Example configuration
├── README.md                      # This file
├── Claude.md                      # Technical documentation
├── SECURITY.md                    # Security policy
├── CONTRIBUTING.md                # Contribution guidelines
├── LICENSE                        # MIT License
├── .gitignore                     # Git ignore rules
├── .bandit                        # Bandit configuration
├── .ruff.toml                     # Ruff configuration
├── mypy.ini                       # Mypy configuration
├── .pre-commit-config.yaml        # Pre-commit hooks
├── .github/
│   └── workflows/
│       └── ci.yml                 # CI/CD pipeline
└── tests/
    ├── __init__.py
    └── test_ai_safety_prompt_generator.py  # Test suite
```

---

## Documentation

- **[README.md](README.md)**: User guide (this file)
- **[Claude.md](Claude.md)**: Technical architecture and design decisions
- **[SECURITY.md](SECURITY.md)**: Security policy and responsible disclosure
- **[CONTRIBUTING.md](CONTRIBUTING.md)**: Contribution guidelines and development workflow
- **[LICENSE](LICENSE)**: MIT License terms

---

## Contributing

We welcome contributions! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for:

- Development setup
- Code style guidelines
- Testing requirements
- Pull request process
- Security considerations

---

## Changelog

### Version 2.0.0 (2025) - Production Release

**Security**
- ✅ Comprehensive input validation and sanitization
- ✅ Path traversal prevention
- ✅ Rate limiting on file operations
- ✅ Secure file permissions (0o600)
- ✅ Audit logging for compliance

**Code Quality**
- ✅ Full type hints coverage
- ✅ 90%+ test coverage
- ✅ Security scanning (Bandit, Safety)
- ✅ Linting (Ruff, Black, mypy)
- ✅ Pre-commit hooks

**Infrastructure**
- ✅ CI/CD pipeline (GitHub Actions)
- ✅ Automated testing across Python 3.9-3.12
- ✅ Multi-OS testing (Linux, macOS, Windows)
- ✅ Package configuration (pyproject.toml)

**Documentation**
- ✅ Comprehensive README
- ✅ Technical architecture (Claude.md)
- ✅ Security policy (SECURITY.md)
- ✅ Contribution guidelines (CONTRIBUTING.md)

### Version 1.0.0 (2024) - Initial Release

- Basic prompt generation
- Command-line interface
- File output support
- Interactive mode

---

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## Support

- **Issues**: [GitHub Issues](https://github.com/stevenrhett/ai-safety-prompt-generator/issues)
- **Security**: See [SECURITY.md](SECURITY.md) for responsible disclosure
- **Discussions**: [GitHub Discussions](https://github.com/stevenrhett/ai-safety-prompt-generator/discussions)

---

## Acknowledgments

- **NIST AI RMF**: Risk management framework for AI systems
- **OWASP**: LLM security guidance and top-10 risks
- **HIPAA**: Data minimization and privacy principles

---

## Contact

For questions, issues, or inquiries, contact **stevenrhett**.

---

**Made with ❤️ for AI safety and privacy**
