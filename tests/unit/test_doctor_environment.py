"""Unit tests for Doctor 2.0 environment diagnostics."""

from __future__ import annotations

import os
import shutil

from superclaude.cli.diagnostics import environment
from superclaude.cli.diagnostics.models import CheckStatus


class TestEnvironmentDiagnostics:
    def test_os_environment_with_path(self, monkeypatch):
        monkeypatch.setenv("PATH", f"C:\\bin{os.pathsep}C:\\usr\\bin")
        res = environment.check_os_environment()
        assert res.status == CheckStatus.PASS

    def test_os_environment_empty_path_warns(self, monkeypatch):
        monkeypatch.setenv("PATH", "")
        res = environment.check_os_environment()
        assert res.status == CheckStatus.WARNING

    def test_tools_availability_uv_missing_warns(self, monkeypatch):
        monkeypatch.setattr(
            shutil,
            "which",
            lambda tool: f"/usr/bin/{tool}" if tool != "uv" else None,
        )
        res = environment.check_tools_availability()
        assert res.status == CheckStatus.WARNING
        assert res.optional is True
        assert res.passed is True

    def test_claude_permissions_missing_dir_skips(self, tmp_path):
        res = environment.check_claude_permissions(claude_dir=tmp_path / "missing")
        assert res.status == CheckStatus.SKIPPED
        assert res.optional is True

    def test_claude_permissions_denied_fails_optional(self, tmp_path, monkeypatch):
        claude_dir = tmp_path / ".claude"
        claude_dir.mkdir()
        monkeypatch.setattr(os, "access", lambda path, mode: False)
        res = environment.check_claude_permissions(claude_dir=claude_dir)
        assert res.status == CheckStatus.FAIL
        assert res.optional is True
        assert res.passed is True
