# Claude.md - AI Safety Prompt Generator

## Project Overview

The **AI Safety & Privacy Reviewer Prompt Generator** is a production-ready Python terminal application designed to generate custom AI safety and privacy reviewer prompts. This tool aligns with NIST AI RMF, OWASP LLM Top-10, and HIPAA data-minimization principles.

## Architecture

### Core Components

1. **Input Validation Layer**: Comprehensive validation and sanitization of all user inputs
2. **Configuration Management**: YAML-based configuration with environment variable override support
3. **Logging Framework**: Structured logging with audit trails for compliance
4. **Prompt Generation Engine**: Template-based prompt generation with security controls
5. **Security Controls**: Input sanitization, path traversal prevention, rate limiting

### Technology Stack

- **Language**: Python 3.9+
- **Configuration**: YAML (PyYAML)
- **Logging**: Standard library `logging` with JSON formatting
- **Type Checking**: mypy with strict mode
- **Testing**: pytest with coverage
- **Linting**: ruff, black, mypy
- **Security Scanning**: bandit, safety

## Security Architecture

### Input Validation & Sanitization

All user inputs undergo multi-layer validation:

1. **Type Validation**: Ensures correct data types
2. **Length Limits**: Prevents buffer overflow and DoS
3. **Character Whitelist**: Allows only safe characters
4. **Path Traversal Prevention**: Validates file paths
5. **Command Injection Prevention**: Sanitizes all inputs

### Data Protection

1. **PII Handling**: No PII is stored or logged
2. **Audit Logging**: All operations logged with timestamps
3. **Secure File Operations**: Atomic writes with proper permissions
4. **Memory Management**: Sensitive data cleared after use
5. **No External Dependencies**: Minimizes supply chain attacks

### Authentication & Authorization

- File system permissions enforced (0600 for sensitive files)
- User context validation
- Rate limiting on file operations

## Data Management

### Configuration Management

Configuration hierarchy (highest to lowest priority):
1. Command-line arguments
2. Environment variables
3. Configuration file (`config.yaml`)
4. Default values

### Logging Strategy

**Structured Logging** with multiple levels:
- **DEBUG**: Development information
- **INFO**: General operational events
- **WARNING**: Non-critical issues
- **ERROR**: Error conditions
- **CRITICAL**: System failures

**Audit Logging** captures:
- Timestamp (ISO 8601)
- User action
- Input parameters (sanitized)
- Output file paths
- Success/failure status

### File Management

1. **Atomic Writes**: Use temporary files with rename
2. **Permission Controls**: 0600 for user-only access
3. **Path Validation**: Prevent directory traversal
4. **Size Limits**: Enforce maximum file sizes
5. **Extension Validation**: Only allow safe extensions

## Processing Methods

### Prompt Generation Workflow

```
User Input → Validation → Sanitization → Template Processing → Output Generation → Audit Log
```

### Error Handling Strategy

1. **Graceful Degradation**: Continue operation when possible
2. **Clear Error Messages**: User-friendly, non-technical language
3. **Secure Error Logging**: No sensitive data in logs
4. **Exit Codes**: Standard POSIX exit codes
5. **Recovery Mechanisms**: Retry logic with exponential backoff

### Rate Limiting

- **File Operations**: Max 10 writes per minute per user
- **Input Attempts**: Max 3 retries per input field
- **Session Duration**: 30-minute timeout for interactive mode

## Development Best Practices

### Code Quality

1. **Type Hints**: All functions have complete type annotations
2. **Docstrings**: Google-style docstrings for all public APIs
3. **Single Responsibility**: Each function has one clear purpose
4. **DRY Principle**: No code duplication
5. **SOLID Principles**: Followed throughout

### Testing Strategy

1. **Unit Tests**: 90%+ code coverage
2. **Integration Tests**: End-to-end workflow testing
3. **Security Tests**: Injection and fuzzing tests
4. **Performance Tests**: Resource usage validation
5. **Regression Tests**: All bug fixes have tests

### CI/CD Pipeline

1. **Pre-commit Hooks**: Linting, formatting, type checking
2. **Automated Testing**: Run on every commit
3. **Security Scanning**: Bandit and Safety checks
4. **Dependency Auditing**: Regular vulnerability scans
5. **Code Coverage**: Enforce minimum 90% coverage

## Deployment

### Installation

```bash
# Clone repository
git clone <repo-url>
cd ai-safety-prompt-generator

# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # Linux/macOS
# venv\Scripts\activate   # Windows

# Install package
pip install -e .

# Install dev dependencies
pip install -e ".[dev]"
```

### Configuration

1. Copy `config.example.yaml` to `config.yaml`
2. Set environment variables (optional):
   - `AISAFETY_LOG_LEVEL`: Logging level
   - `AISAFETY_LOG_FILE`: Log file path
   - `AISAFETY_CONFIG_FILE`: Config file path
3. Adjust settings in `config.yaml`

### Running

```bash
# Interactive mode
ai-safety-prompt-generator

# Command-line mode
ai-safety-prompt-generator \
  --country US \
  --context "Healthcare chatbot" \
  --data-types "PII,PHI" \
  --sharing "private" \
  --risk-tolerance low
```

## Monitoring & Maintenance

### Health Checks

1. **Log Monitoring**: Check for ERROR and CRITICAL logs
2. **File System**: Monitor disk space and permissions
3. **Resource Usage**: CPU and memory monitoring
4. **Audit Trails**: Review security logs regularly

### Maintenance Tasks

1. **Weekly**: Review audit logs
2. **Monthly**: Update dependencies
3. **Quarterly**: Security audit
4. **Yearly**: Compliance review (NIST, OWASP, HIPAA)

### Incident Response

1. **Detection**: Automated monitoring alerts
2. **Triage**: Classify severity (P0-P4)
3. **Mitigation**: Stop operation if needed
4. **Recovery**: Restore from known good state
5. **Post-Mortem**: Document lessons learned

## Compliance

### Standards Adherence

1. **NIST AI RMF**: Govern, Map, Measure, Manage framework
2. **OWASP LLM Top-10**: Protection against LLM-specific risks
3. **HIPAA**: Data minimization and privacy principles
4. **CWE/SANS Top-25**: Common weakness prevention
5. **GDPR**: Data protection by design

### Audit Requirements

- All operations logged with timestamps
- User actions tracked (non-PII)
- Configuration changes versioned
- Security events flagged
- Compliance reports generated

## Troubleshooting

### Common Issues

1. **Permission Denied**: Check file permissions (should be 0600)
2. **Invalid Input**: Review validation rules in documentation
3. **Configuration Error**: Validate YAML syntax
4. **Import Error**: Ensure virtual environment is activated
5. **Rate Limited**: Wait before retrying operations

### Debug Mode

```bash
# Enable debug logging
export AISAFETY_LOG_LEVEL=DEBUG
ai-safety-prompt-generator --debug
```

## Contributing

See `CONTRIBUTING.md` for:
- Code style guidelines
- Commit message format
- Pull request process
- Security disclosure policy

## Version History

- **v2.0.0** (2025): Production-ready release with security hardening
  - Input validation and sanitization
  - Audit logging
  - Configuration management
  - Comprehensive testing
  - CI/CD pipeline

- **v1.0.0** (2024): Initial release
  - Basic prompt generation
  - Command-line interface
  - File output support

## Support

- **Documentation**: See README.md
- **Issues**: GitHub Issues
- **Security**: See SECURITY.md for responsible disclosure

## License

See LICENSE file for details.
