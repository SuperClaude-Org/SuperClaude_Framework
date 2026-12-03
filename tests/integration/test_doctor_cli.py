"""Integration and safety tests for `superclaude doctor` CLI."""

from __future__ import annotations

import json
import subprocess

from click.testing import CliRunner

from superclaude.cli import doctor as doctor_mod
from superclaude.cli.diagnostics.models import (
    CheckResult,
    CheckStatus,
    DiagnosticReport,
)
from superclaude.cli.main import main


class TestDoctorCliIntegration:
    def test_cli_doctor_healthy_exit_zero_and_message(self, monkeypatch):
        healthy_report = DiagnosticReport(
            version="4.3.1",
            checks=[
                CheckResult(
                    id="install.python_version",
                    name="Python version",
                    category="installation",
                    status=CheckStatus.PASS,
                    message="OK",
                ),
                CheckResult(
                    id="integration.claude_cli",
                    name="Claude Code CLI",
                    category="integration",
                    status=CheckStatus.SKIPPED,
                    message="Not installed (optional)",
                    optional=True,
                ),
            ],
        )
        monkeypatch.setattr(
            doctor_mod,
            "run_doctor_report",
            lambda verbose=False, category=None: healthy_report,
        )

        runner = CliRunner()
        result = runner.invoke(main, ["doctor"])
        assert result.exit_code == 0
        assert "SuperClaude is healthy" in result.output

    def test_cli_doctor_optional_warning_exits_zero(self, monkeypatch):
        warn_report = DiagnosticReport(
            version="4.3.1",
            checks=[
                CheckResult(
                    id="mcp.executables",
                    name="MCP executables",
                    category="mcp",
                    status=CheckStatus.WARNING,
                    message="npx missing",
                    optional=True,
                )
            ],
        )
        monkeypatch.setattr(
            doctor_mod,
            "run_doctor_report",
            lambda verbose=False, category=None: warn_report,
        )

        runner = CliRunner()
        result = runner.invoke(main, ["doctor", "--verbose"])
        assert result.exit_code == 0
        assert "SuperClaude is healthy" in result.output

    def test_cli_doctor_required_failure_exits_one(self, monkeypatch):
        fail_report = DiagnosticReport(
            version="4.3.1",
            checks=[
                CheckResult(
                    id="install.python_version",
                    name="Python version",
                    category="installation",
                    status=CheckStatus.FAIL,
                    message="Unsupported Python",
                    optional=False,
                )
            ],
        )
        monkeypatch.setattr(
            doctor_mod,
            "run_doctor_report",
            lambda verbose=False, category=None: fail_report,
        )

        runner = CliRunner()
        result = runner.invoke(main, ["doctor"])
        assert result.exit_code == 1
        assert "required check(s) failed" in result.output

    def test_cli_doctor_json_and_category_flags(self):
        runner = CliRunner()
        result = runner.invoke(main, ["doctor", "--category", "environment", "--json"])
        assert result.exit_code == 0
        payload = json.loads(result.output)
        assert payload["passed"] is True
        assert all(c["category"] == "environment" for c in payload["checks"])

    def test_cli_doctor_is_read_only_and_never_leaks_secrets(
        self, tmp_path, monkeypatch
    ):
        fake_home = tmp_path / "home"
        fake_home.mkdir()
        (fake_home / ".claude.json").write_text(
            json.dumps({"mcpServers": {"tavily": {"command": "npx -y tavily-mcp"}}}),
            encoding="utf-8",
        )
        secret = "tvly-secret-do-not-leak-12345"
        monkeypatch.setenv("TAVILY_API_KEY", secret)
        monkeypatch.setenv("HOME", str(fake_home))
        monkeypatch.setenv("USERPROFILE", str(fake_home))

        # Ensure subprocess.run is never invoked with shell=True
        orig_run = subprocess.run

        def guarded_run(*args, **kwargs):
            assert kwargs.get("shell", False) is False
            return orig_run(*args, **kwargs)

        monkeypatch.setattr(subprocess, "run", guarded_run)

        before_files = sorted(p.name for p in fake_home.iterdir())
        runner = CliRunner()
        result = runner.invoke(main, ["doctor", "--category", "mcp", "--json"])
        after_files = sorted(p.name for p in fake_home.iterdir())

        assert result.exit_code == 0
        assert before_files == after_files
        assert secret not in result.output
