"""Unit tests for Doctor 2.0 data models and security utilities."""

from __future__ import annotations

import subprocess
from pathlib import Path
from unittest.mock import MagicMock

from superclaude.cli.diagnostics.models import (
    CheckResult,
    CheckStatus,
    DiagnosticReport,
)
from superclaude.cli.diagnostics.security import (
    env_var_status,
    is_broken_symlink,
    redact_secrets,
    run_safe_command,
    safe_resolve_within,
)


class TestCheckModels:
    """Tests for CheckStatus, CheckResult, and DiagnosticReport."""

    def test_all_statuses_and_passed_flag(self):
        results = [
            CheckResult("a", "A", "installation", CheckStatus.PASS, "ok"),
            CheckResult("b", "B", "environment", CheckStatus.WARNING, "warn"),
            CheckResult("c", "C", "integration", CheckStatus.SKIPPED, "skip"),
            CheckResult("d", "D", "mcp", CheckStatus.FAIL, "opt fail", optional=True),
            CheckResult(
                "e", "E", "installation", CheckStatus.FAIL, "req fail", optional=False
            ),
        ]

        assert results[0].passed is True
        assert results[1].passed is True
        assert results[2].passed is True
        assert results[3].passed is True
        assert results[4].passed is False

    def test_report_aggregation_required_vs_optional(self):
        optional_only = DiagnosticReport(
            version="4.3.1",
            checks=[
                CheckResult("a", "A", "installation", CheckStatus.PASS, "ok"),
                CheckResult(
                    "b", "B", "mcp", CheckStatus.WARNING, "warn", optional=True
                ),
                CheckResult(
                    "c", "C", "integration", CheckStatus.SKIPPED, "skip", optional=True
                ),
            ],
        )
        assert optional_only.overall_passed is True
        assert optional_only.overall_status == CheckStatus.WARNING
        assert optional_only.summary == {
            "total": 3,
            "passed": 1,
            "warning": 1,
            "failed": 0,
            "skipped": 1,
        }

        with_failure = DiagnosticReport(
            version="4.3.1",
            checks=[
                CheckResult("a", "A", "installation", CheckStatus.PASS, "ok"),
                CheckResult("b", "B", "installation", CheckStatus.FAIL, "broken"),
            ],
        )
        assert with_failure.overall_passed is False
        assert with_failure.overall_status == CheckStatus.FAIL

    def test_report_serialization(self):
        report = DiagnosticReport(
            version="4.3.1",
            checks=[
                CheckResult(
                    id="install.python",
                    name="Python",
                    category="installation",
                    status=CheckStatus.PASS,
                    message="OK",
                    details=["3.12"],
                    remediation=None,
                    optional=False,
                )
            ],
        )
        data = report.to_dict()
        assert data["version"] == "4.3.1"
        assert data["status"] == "PASS"
        assert data["passed"] is True
        assert data["checks"][0]["id"] == "install.python"
        assert data["checks"][0]["status"] == "PASS"


class TestSecurityHelpers:
    """Tests for secret redaction, safe paths, and safe subprocess execution."""

    def test_redact_secrets(self):
        raw = (
            "Authorization: Bearer supersecret123 "
            "api_key=my_generic_key "
            'token="quoted_tok_123" '
            "password=hunter2 "
            "ghp_1234567890abcdef "
            "sk-proj-OpenAIKey1234567890 "
            "sk-ant-api03-AnthropicKey123456 "
            "tvly-abcdef123456"
        )
        redacted = redact_secrets(raw)
        for secret in (
            "supersecret123",
            "my_generic_key",
            "quoted_tok_123",
            "hunter2",
            "ghp_1234567890abcdef",
            "sk-proj-OpenAIKey1234567890",
            "sk-ant-api03-AnthropicKey123456",
            "tvly-abcdef123456",
        ):
            assert secret not in redacted
        assert "[REDACTED]" in redacted

    def test_redact_secrets_json_style(self):
        raw = (
            '{"api_key": "secret123", "token": "tok456", '
            '"password": "pw789", "secret": "sec000"}'
        )
        redacted = redact_secrets(raw)
        for secret in ("secret123", "tok456", "pw789", "sec000"):
            assert secret not in redacted
        assert redacted.count("[REDACTED]") == 4

    def test_redact_secrets_preserves_normal_diagnostic_text(self):
        normal = "SuperClaude 4.3.1 installed at C:\\Users\\dev\\repo (status: PASS)"
        assert redact_secrets(normal) == normal

    def test_env_var_status_never_returns_value(self, monkeypatch):
        monkeypatch.setenv("TEST_SECRET_KEY", "my-super-secret-value")
        monkeypatch.delenv("TEST_MISSING_KEY", raising=False)

        assert env_var_status("TEST_SECRET_KEY", required=True) == "SET"
        assert env_var_status("TEST_MISSING_KEY", required=True) == "MISSING"
        assert env_var_status("TEST_MISSING_KEY", required=False) == "NOT REQUIRED"
        assert env_var_status(None) == "NOT REQUIRED"
        assert env_var_status("   ") == "UNKNOWN"

    def test_safe_resolve_within(self, tmp_path):
        base = tmp_path / "base"
        base.mkdir()
        inside = base / "sub" / "file.txt"
        assert safe_resolve_within(base, inside) == inside.resolve()

        outside = tmp_path / "outside.txt"
        assert safe_resolve_within(base, outside) is None

    def test_is_broken_symlink(self, tmp_path, monkeypatch):
        normal = tmp_path / "normal.txt"
        normal.write_text("ok", encoding="utf-8")
        assert is_broken_symlink(normal) is False

        fake_symlink = MagicMock(spec=Path)
        fake_symlink.is_symlink.return_value = True
        fake_symlink.exists.return_value = False
        assert is_broken_symlink(fake_symlink) is True

    def test_run_safe_command_never_uses_shell(self, monkeypatch):
        calls = []

        def fake_run(cmd, **kwargs):
            calls.append((cmd, kwargs))
            proc = MagicMock()
            proc.returncode = 0
            proc.stdout = "ok"
            proc.stderr = ""
            return proc

        monkeypatch.setattr(subprocess, "run", fake_run)
        res = run_safe_command(["echo", "hello"], timeout=2.0)
        assert res == (0, "ok", "")
        assert calls[0][1]["shell"] is False
        assert calls[0][1]["timeout"] == 2.0

    def test_run_safe_command_handles_timeout(self, monkeypatch):
        def raise_timeout(*args, **kwargs):
            raise subprocess.TimeoutExpired(cmd="slow", timeout=1.0)

        monkeypatch.setattr(subprocess, "run", raise_timeout)
        assert run_safe_command(["slow"], timeout=1.0) is None
