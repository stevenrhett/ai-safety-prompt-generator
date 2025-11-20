# Security Policy

## Supported Versions

| Version | Supported          |
| ------- | ------------------ |
| 2.0.x   | :white_check_mark: |
| 1.0.x   | :x:                |

## Security Features

This project implements comprehensive security controls:

### Input Validation & Sanitization
- All user inputs are validated and sanitized
- Maximum input length enforcement (500 characters)
- Character whitelist validation
- Null byte detection and rejection
- Country code validation (ISO format)

### Path Traversal Prevention
- File path validation and normalization
- Base directory restriction
- Filename character validation
- File extension whitelist
- Symbolic link resolution

### Rate Limiting
- File operations limited to 10 per minute
- Prevents resource exhaustion attacks
- Automatic cleanup of expired rate limit entries

### Secure File Operations
- Atomic file writes using temporary files
- File permissions set to 0o600 (user read/write only)
- File size limits (10 MB maximum)
- Safe file extension validation

### Audit Logging
- All operations logged with timestamps (ISO 8601)
- User actions tracked (non-PII)
- Success/failure status recorded
- Structured logging in JSON format
- No sensitive data in logs

### Error Handling
- Secure error messages (no sensitive data exposure)
- Graceful degradation
- Proper exit codes (POSIX compliant)
- Exception logging with full context

## Reporting a Vulnerability

**Please do not report security vulnerabilities through public GitHub issues.**

Instead, please report them via email to: [stevenrhett] (security contact)

Please include:

1. **Description**: Clear description of the vulnerability
2. **Impact**: Potential impact and severity assessment
3. **Reproduction**: Step-by-step instructions to reproduce
4. **Environment**: Python version, OS, and other relevant details
5. **Suggested Fix**: If you have a proposed solution

You should receive a response within 48 hours. If the issue is confirmed, we will:

1. Acknowledge receipt of your report
2. Provide an estimated timeline for a fix
3. Notify you when the fix is released
4. Credit you in the security advisory (unless you prefer to remain anonymous)

## Security Best Practices for Users

### Installation
```bash
# Always verify the source
git clone <official-repo-url>
cd ai-safety-prompt-generator

# Use virtual environment
python3 -m venv venv
source venv/bin/activate

# Install in development mode for auditing
pip install -e .
```

### Configuration
```bash
# Create config file with secure permissions
cp config.example.yaml config.yaml
chmod 600 config.yaml

# Set environment variables securely
export AISAFETY_LOG_LEVEL=INFO
export AISAFETY_LOG_FILE=/secure/path/audit.log
```

### Running
```bash
# Review code before running
less ai_safety_prompt_generator.py

# Run with minimal privileges
python ai_safety_prompt_generator.py

# Check audit logs regularly
tail -f ai_safety_audit.log
```

### File Operations
- Only save outputs to directories you control
- Review file permissions after saving
- Don't save outputs to shared directories
- Don't save sensitive information in prompts

## Security Checklist

- [ ] Code reviewed for security issues
- [ ] Input validation on all user inputs
- [ ] Path traversal protection implemented
- [ ] Rate limiting configured
- [ ] Audit logging enabled
- [ ] File permissions properly set
- [ ] Dependencies scanned for vulnerabilities
- [ ] Unit tests cover security scenarios
- [ ] CI/CD includes security scanning
- [ ] Documentation includes security guidance

## Vulnerability Disclosure Timeline

1. **Day 0**: Vulnerability reported
2. **Day 1-2**: Initial triage and acknowledgment
3. **Day 3-7**: Investigation and fix development
4. **Day 8-14**: Testing and verification
5. **Day 15**: Security advisory and patch release
6. **Day 30**: Full public disclosure

## Compliance

This project aligns with:

- **NIST AI RMF**: Risk management framework for AI systems
- **OWASP LLM Top-10**: LLM-specific security risks
- **HIPAA**: Data minimization principles
- **CWE/SANS Top-25**: Common weakness enumeration
- **GDPR**: Data protection by design and default

## Security Scanning

We use automated security scanning:

- **Bandit**: Python security linter
- **Safety**: Dependency vulnerability scanner
- **Ruff**: Includes security-focused linting rules
- **GitHub Dependabot**: Automated dependency updates
- **GitHub CodeQL**: Static analysis (if enabled)

## Known Limitations

1. **No Network Operations**: Tool operates entirely offline
2. **No External Dependencies**: Minimizes supply chain risk
3. **Local File Access Only**: Cannot access network resources
4. **No Encryption**: Files saved in plaintext (use OS-level encryption)
5. **No Authentication**: Relies on OS user permissions

## Security Acknowledgments

We thank the security research community for helping keep this project secure.

### Hall of Fame
(Security researchers who have responsibly disclosed vulnerabilities will be listed here)

## License

See [LICENSE](LICENSE) file for details.
