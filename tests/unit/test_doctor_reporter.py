"""Unit tests for Doctor 2.0 reporter and backward-compatible facade."""

from __future__ import annotations

import json

from superclaude.cli import doctor
from superclaude.cli.diagnostics.models import (
    CheckResult,
    CheckStatus,
    DiagnosticReport,
)
from superclaude.cli.diagnostics.reporter import render_json, render_terminal


class TestReporter:
    def _sample_report(self, passed: bool = True) -> DiagnosticReport:
        checks = [
            CheckResult(
                id="install.python_version",
                name="Python version",
                category="installation",
                status=CheckStatus.PASS,
                message="Python 3.12.0 is supported",
                details=["Executable: /usr/bin/python"],
            ),
            CheckResult(
                id="mcp.configs",
                name="MCP configuration files",
                category="mcp",
                status=CheckStatus.WARNING if passed else CheckStatus.FAIL,
                message="Sample issue",
                details=["Detail line"],
                remediation="Fix it",
                optional=passed,
            ),
        ]
        return DiagnosticReport(checks=checks, version="4.3.1")

    def test_render_terminal_normal_and_verbose(self):
        report = self._sample_report(passed=True)
        normal = render_terminal(report, verbose=False)
        assert "SuperClaude Doctor" in normal
        assert "SuperClaude is healthy" in normal
        assert "Detail line" not in normal

        verbose = render_terminal(report, verbose=True)
        assert "Detail line" in verbose
        assert "Fix: Fix it" in verbose

    def test_render_json_is_valid_json(self):
        report = self._sample_report(passed=True)
        raw = render_json(report)
        parsed = json.loads(raw)
        assert parsed["version"] == "4.3.1"
        assert parsed["passed"] is True
        assert len(parsed["checks"]) == 2

    def test_run_doctor_backward_compatible_schema(self):
        result = doctor.run_doctor(verbose=False, category="environment")
        assert isinstance(result, dict)
        assert "checks" in result
        assert "passed" in result
        assert isinstance(result["passed"], bool)
        assert len(result["checks"]) > 0
        for item in result["checks"]:
            assert "name" in item
            assert "passed" in item
            assert "details" in item
