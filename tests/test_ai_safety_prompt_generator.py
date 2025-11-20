#!/usr/bin/env python3
"""Unit tests for AI Safety Prompt Generator.

Tests cover:
- Input validation and sanitization
- Security controls (path traversal, injection attacks)
- Rate limiting
- File operations
- Prompt generation
- Error handling
"""

import os
import tempfile
import time
from pathlib import Path
from unittest.mock import MagicMock, patch

import pytest

# Import functions to test
import ai_safety_prompt_generator as app


class TestInputSanitization:
    """Test input validation and sanitization."""

    def test_sanitize_valid_string(self) -> None:
        """Test sanitizing a valid string."""
        result = app.sanitize_string("Hello World 123")
        assert result == "Hello World 123"

    def test_sanitize_string_with_special_chars(self) -> None:
        """Test sanitizing string with allowed special characters."""
        result = app.sanitize_string("test-file_name.txt, item1")
        assert result == "test-file_name.txt, item1"

    def test_sanitize_string_too_long(self) -> None:
        """Test that overly long strings are rejected."""
        long_string = "a" * (app.MAX_INPUT_LENGTH + 1)
        with pytest.raises(app.ValidationError, match="exceeds maximum length"):
            app.sanitize_string(long_string)

    def test_sanitize_string_with_null_byte(self) -> None:
        """Test that null bytes are rejected (injection attack prevention)."""
        with pytest.raises(app.ValidationError, match="Null bytes not allowed"):
            app.sanitize_string("test\x00injection")

    @pytest.mark.security
    def test_sanitize_string_with_invalid_chars(self) -> None:
        """Test that invalid characters are rejected."""
        with pytest.raises(app.ValidationError, match="invalid characters"):
            app.sanitize_string("test<script>alert('xss')</script>")

    def test_sanitize_non_string(self) -> None:
        """Test that non-string types are rejected."""
        with pytest.raises(app.ValidationError, match="Expected string"):
            app.sanitize_string(123)  # type: ignore


class TestCountryValidation:
    """Test country code validation."""

    def test_valid_country_code_2_letters(self) -> None:
        """Test valid 2-letter country code."""
        result = app.validate_country_code("us")
        assert result == "US"

    def test_valid_country_code_3_letters(self) -> None:
        """Test valid 3-letter country code."""
        result = app.validate_country_code("usa")
        assert result == "USA"

    def test_invalid_country_code_too_short(self) -> None:
        """Test that single letter is rejected."""
        with pytest.raises(app.ValidationError, match="Invalid country code"):
            app.validate_country_code("u")

    def test_invalid_country_code_too_long(self) -> None:
        """Test that 4+ letters are rejected."""
        with pytest.raises(app.ValidationError, match="Invalid country code"):
            app.validate_country_code("usaa")

    def test_invalid_country_code_with_numbers(self) -> None:
        """Test that numbers are rejected."""
        with pytest.raises(app.ValidationError, match="Invalid country code"):
            app.validate_country_code("U1")


class TestFilePathValidation:
    """Test file path validation and security."""

    def test_valid_file_path(self, tmp_path: Path) -> None:
        """Test valid file path within allowed directory."""
        file_path = "test_output.txt"
        result = app.validate_file_path(file_path, tmp_path)
        assert result.parent == tmp_path
        assert result.name == "test_output.txt"

    @pytest.mark.security
    def test_path_traversal_attack(self, tmp_path: Path) -> None:
        """Test that path traversal attacks are blocked."""
        with pytest.raises(app.SecurityError, match="Path traversal detected"):
            app.validate_file_path("../../etc/passwd", tmp_path)

    @pytest.mark.security
    def test_invalid_filename_chars(self, tmp_path: Path) -> None:
        """Test that invalid filename characters are rejected."""
        with pytest.raises(app.SecurityError, match="Invalid filename"):
            app.validate_file_path("test<file>.txt", tmp_path)

    @pytest.mark.security
    def test_invalid_file_extension(self, tmp_path: Path) -> None:
        """Test that invalid file extensions are rejected."""
        with pytest.raises(app.SecurityError, match="Invalid file extension"):
            app.validate_file_path("test.exe", tmp_path)

    def test_allowed_extensions(self, tmp_path: Path) -> None:
        """Test that all allowed extensions work."""
        for ext in app.ALLOWED_FILE_EXTENSIONS:
            result = app.validate_file_path(f"test{ext}", tmp_path)
            assert result.suffix == ext


class TestRateLimiting:
    """Test rate limiting functionality."""

    def test_rate_limit_enforcement(self) -> None:
        """Test that rate limits are enforced."""
        # Clear any existing operations
        app._file_operations.clear()

        # Should allow up to MAX_FILE_OPS_PER_MINUTE operations
        for i in range(app.MAX_FILE_OPS_PER_MINUTE):
            app.check_rate_limit("test_op")

        # Next operation should be rate limited
        with pytest.raises(app.RateLimitError, match="Rate limit exceeded"):
            app.check_rate_limit("test_op")

    def test_rate_limit_reset_after_time(self) -> None:
        """Test that rate limits reset after time window."""
        app._file_operations.clear()

        # Fill up the rate limit
        for _ in range(app.MAX_FILE_OPS_PER_MINUTE):
            app.check_rate_limit("test_op_2")

        # Simulate time passing
        app._file_operations["test_op_2"] = [
            time.time() - 61 for _ in range(app.MAX_FILE_OPS_PER_MINUTE)
        ]

        # Should now allow operation
        app.check_rate_limit("test_op_2")  # Should not raise


class TestPromptGeneration:
    """Test prompt generation."""

    def test_generate_prompt_basic(self) -> None:
        """Test basic prompt generation."""
        inputs = {
            "country": "US",
            "context": "Healthcare chatbot",
            "data_types": "PII, PHI",
            "sharing": "private",
            "risk_tolerance": "low"
        }
        prompt = app.generate_prompt(inputs)

        # Check that all inputs are included
        assert "US" in prompt
        assert "Healthcare chatbot" in prompt
        assert "PII, PHI" in prompt
        assert "private" in prompt
        assert "low" in prompt

        # Check for key sections
        assert "PRE-CHECK" in prompt
        assert "MEASURE" in prompt
        assert "MANAGE" in prompt
        assert "SAFETY CONTROLS" in prompt
        assert "NIST AI RMF" in prompt
        assert "OWASP LLM Top-10" in prompt


class TestSecureFileSaving:
    """Test secure file saving operations."""

    def test_save_prompt_securely(self, tmp_path: Path) -> None:
        """Test saving prompt with secure permissions."""
        file_path = tmp_path / "test_output.txt"
        prompt = "Test prompt content"

        app._file_operations.clear()  # Clear rate limit
        app.save_prompt_securely(prompt, file_path)

        # Check file exists and has correct content
        assert file_path.exists()
        assert file_path.read_text() == prompt

        # Check file permissions (Unix-like systems only)
        if os.name != 'nt':  # Skip on Windows
            stat_info = file_path.stat()
            # Check that file is user read/write only (0o600)
            assert stat_info.st_mode & 0o777 == 0o600

    def test_save_prompt_rate_limited(self, tmp_path: Path) -> None:
        """Test that file saving is rate limited."""
        app._file_operations.clear()

        # Fill up the rate limit
        for i in range(app.MAX_FILE_OPS_PER_MINUTE):
            file_path = tmp_path / f"test_{i}.txt"
            app.save_prompt_securely(f"Content {i}", file_path)

        # Next save should be rate limited
        file_path = tmp_path / "test_fail.txt"
        with pytest.raises(app.RateLimitError):
            app.save_prompt_securely("Content", file_path)

    def test_save_prompt_file_too_large(self, tmp_path: Path) -> None:
        """Test that oversized files are rejected."""
        app._file_operations.clear()
        file_path = tmp_path / "large_file.txt"
        large_content = "x" * (app.MAX_FILE_SIZE + 1)

        with pytest.raises(IOError, match="exceeds maximum"):
            app.save_prompt_securely(large_content, file_path)


class TestArgumentValidation:
    """Test command-line argument validation."""

    def test_validate_risk_tolerance(self) -> None:
        """Test risk tolerance validation."""
        args = MagicMock()
        args.risk_tolerance = "medium"
        args.sharing = None
        args.country = None
        args.context = None
        args.data_types = None

        app.validate_and_normalize_args(args)
        assert args.risk_tolerance == "med"

    def test_validate_sharing(self) -> None:
        """Test sharing validation."""
        args = MagicMock()
        args.risk_tolerance = None
        args.sharing = "private"
        args.country = None
        args.context = None
        args.data_types = None

        app.validate_and_normalize_args(args)
        assert args.sharing == "private"

    def test_invalid_risk_tolerance_exits(self) -> None:
        """Test that invalid risk tolerance causes exit."""
        args = MagicMock()
        args.risk_tolerance = "invalid"
        args.sharing = None
        args.country = None
        args.context = None
        args.data_types = None

        with pytest.raises(SystemExit):
            app.validate_and_normalize_args(args)


class TestLogging:
    """Test logging and audit functionality."""

    def test_setup_logging(self) -> None:
        """Test logger setup."""
        logger = app.setup_logging("INFO")
        assert logger.name == "ai_safety_prompt_generator"
        assert logger.level == 20  # INFO level

    def test_audit_log_entry(self) -> None:
        """Test audit log entry creation."""
        inputs = {
            "country": "US",
            "context": "Test context",
            "data_types": "PII",
            "sharing": "private",
            "risk_tolerance": "low"
        }

        # Should not raise
        app.create_audit_log_entry("test_action", inputs, True, "/tmp/test.txt")


class TestIntegration:
    """Integration tests."""

    @pytest.mark.integration
    def test_full_workflow_with_mocked_input(self, tmp_path: Path, monkeypatch) -> None:
        """Test full workflow with mocked user input."""
        app._file_operations.clear()

        # Mock user inputs
        inputs_list = ["US", "Test chatbot", "PII", "private", "low", "y", "output.txt"]
        input_iterator = iter(inputs_list)

        def mock_input(prompt: str) -> str:
            return next(input_iterator)

        monkeypatch.setattr('builtins.input', mock_input)
        monkeypatch.chdir(tmp_path)

        # Run main
        with patch('sys.argv', ['ai_safety_prompt_generator.py']):
            result = app.main()

        assert result == 0
        assert (tmp_path / "output.txt").exists()


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
