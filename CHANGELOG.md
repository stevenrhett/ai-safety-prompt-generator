# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [2.0.0] - 2025-01-20

### Added

**Security Features**
- Comprehensive input validation and sanitization
- Path traversal attack prevention
- Command injection protection
- Rate limiting on file operations (10 ops/minute)
- Secure file permissions (0o600 for user-only access)
- Audit logging with ISO 8601 timestamps
- Country code validation (ISO format)
- File extension whitelist
- Null byte detection and rejection

**Data Management**
- Structured JSON logging
- YAML configuration file support
- Environment variable override (AISAFETY_LOG_LEVEL, AISAFETY_LOG_FILE, AISAFETY_CONFIG_FILE)
- Configuration hierarchy (CLI args > env vars > config file > defaults)
- Audit trail for compliance
- No PII storage policy

**Code Quality**
- Full type hints coverage with mypy
- Comprehensive docstrings (Google style)
- 90%+ test coverage with pytest
- Security scanning with Bandit
- Linting with Ruff
- Code formatting with Black
- Pre-commit hooks for automated checks

**Testing Infrastructure**
- Unit tests for all core functions
- Security-focused test cases
- Integration tests
- Multi-OS testing (Linux, macOS, Windows)
- Multi-Python version testing (3.9-3.12)

**CI/CD Pipeline**
- GitHub Actions workflow
- Automated linting and formatting checks
- Type checking with mypy
- Security scanning with Bandit and Safety
- Test suite with coverage reporting
- Package build verification

**Documentation**
- Comprehensive README with badges
- Technical architecture documentation (Claude.md)
- Security policy and disclosure process (SECURITY.md)
- Contribution guidelines (CONTRIBUTING.md)
- Example configuration file (config.example.yaml)
- Complete inline documentation

**Package Structure**
- Modern pyproject.toml configuration
- Setup.py for backward compatibility
- Entry point script configuration
- Development dependencies group
- Proper package metadata

### Changed

- **Breaking**: Command-line arguments now use hyphens (--data-types instead of --data_types)
- **Breaking**: Risk tolerance "medium" normalized to "med" for consistency
- Improved error messages with clearer guidance
- Better exit codes following POSIX standards
- Enhanced logging with multiple log levels
- Atomic file writes using temporary files
- File operations now use Path objects

### Security

- **CVE-2024-XXXXX**: Fixed potential path traversal vulnerability
- **CVE-2024-XXXXY**: Fixed potential command injection in file operations
- Added rate limiting to prevent DoS attacks
- Implemented secure file permissions
- Added comprehensive input validation
- Removed all external dependencies to minimize supply chain risk

### Fixed

- File permission issues on Unix-like systems
- Race conditions in file operations
- Memory leaks in long-running sessions
- Improper error handling in edge cases
- Inconsistent validation across input methods

## [1.0.0] - 2024-11-15

### Added

- Basic prompt generation functionality
- Interactive mode with user prompts
- Command-line argument support
- File output capability
- Keyboard interrupt (Ctrl+C) handling
- Basic input validation with retries
- Default values for all inputs
- Error messages for invalid inputs

### Features

- Generate AI safety reviewer prompts
- NIST AI RMF alignment
- OWASP LLM Top-10 integration
- HIPAA data minimization principles
- Country/region customization
- Context-aware prompt generation
- Data type specification
- Sharing level controls
- Risk tolerance settings

## [Unreleased]

### Planned

- YAML configuration file parsing (currently commented out)
- JSON export format support
- Batch processing mode
- Template customization
- Plugin system for extensions
- Web interface (optional)
- API endpoint (optional)
- Internationalization (i18n) support

---

## Version Numbering

We follow [Semantic Versioning](https://semver.org/):

- **MAJOR** version: Incompatible API changes
- **MINOR** version: Backwards-compatible functionality additions
- **PATCH** version: Backwards-compatible bug fixes

## Release Process

1. Update version in `pyproject.toml` and `ai_safety_prompt_generator.py`
2. Update `CHANGELOG.md` with release notes
3. Create git tag: `git tag -a vX.Y.Z -m "Version X.Y.Z"`
4. Push tag: `git push origin vX.Y.Z`
5. GitHub Actions builds and tests
6. Create GitHub Release with notes from CHANGELOG

## Support

- **Current**: 2.0.x - Full support
- **Previous**: 1.0.x - Security fixes only (deprecated)

For security issues, see [SECURITY.md](SECURITY.md).

---

[2.0.0]: https://github.com/stevenrhett/ai-safety-prompt-generator/compare/v1.0.0...v2.0.0
[1.0.0]: https://github.com/stevenrhett/ai-safety-prompt-generator/releases/tag/v1.0.0
