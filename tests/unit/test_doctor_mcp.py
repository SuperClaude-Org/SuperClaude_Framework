"""Unit tests for Doctor 2.0 MCP diagnostics."""

from __future__ import annotations

import json
import os
import shutil

from superclaude.cli.diagnostics import mcp
from superclaude.cli.diagnostics.models import CheckStatus


class TestMcpDiagnostics:
    def test_missing_mcp_configs_skip(self, tmp_path):
        res = mcp.check_mcp_configs(home_dir=tmp_path, project_dir=tmp_path)
        assert res.status == CheckStatus.SKIPPED
        assert res.optional is True

    def test_invalid_mcp_json_fails(self, tmp_path):
        (tmp_path / ".mcp.json").write_text("{not-json", encoding="utf-8")
        res = mcp.check_mcp_configs(home_dir=tmp_path, project_dir=tmp_path)
        assert res.status == CheckStatus.FAIL
        assert res.optional is True

    def test_invalid_utf8_mcp_json_fails_safely(self, tmp_path):
        (tmp_path / ".mcp.json").write_bytes(b"\xff\xfe\x00\x80")
        res = mcp.check_mcp_configs(home_dir=tmp_path, project_dir=tmp_path)
        assert res.status == CheckStatus.FAIL
        assert any("Invalid UTF-8" in d for d in res.details)

    def test_windows_path_with_spaces_and_posix_command(self, tmp_path, monkeypatch):
        win_exe = r"C:\Program Files\My Tools\mcp-server.exe"
        posix_exe = "/usr/local/bin/npx"
        config = {
            "mcpServers": {
                "win_tool": {"command": win_exe, "args": ["--stdio"]},
                "posix_tool": {"command": posix_exe, "args": ["-y", "pkg"]},
            }
        }
        (tmp_path / ".mcp.json").write_text(json.dumps(config), encoding="utf-8")

        seen_cmds = []

        def fake_resolve(binary):
            seen_cmds.append(binary)
            return binary

        monkeypatch.setattr(mcp, "_resolve_executable", fake_resolve)
        res = mcp.check_mcp_executables(home_dir=tmp_path, project_dir=tmp_path)
        assert res.status == CheckStatus.PASS
        assert win_exe in seen_cmds
        assert posix_exe in seen_cmds

    def test_real_executable_resolution_with_spaces_in_dir(self, tmp_path):
        spaced_dir = tmp_path / "dir with spaces"
        spaced_dir.mkdir()
        exe_name = "mcp-server.cmd" if os.name == "nt" else "mcp-server"
        exe_path = spaced_dir / exe_name
        exe_path.write_text(
            "@echo off\n" if os.name == "nt" else "#!/bin/sh\n", encoding="utf-8"
        )
        if os.name != "nt":
            exe_path.chmod(0o755)

        resolved = mcp._resolve_executable(str(exe_path))
        assert resolved is not None
        assert os.path.normcase(resolved) == os.path.normcase(str(exe_path))

        config = {
            "mcpServers": {
                "spaced_tool": {"command": str(exe_path), "args": ["--stdio"]},
            }
        }
        (tmp_path / ".mcp.json").write_text(json.dumps(config), encoding="utf-8")
        res = mcp.check_mcp_executables(home_dir=tmp_path, project_dir=tmp_path)
        assert res.status == CheckStatus.PASS

    def test_valid_mcp_config_and_missing_executable_warns(self, tmp_path, monkeypatch):
        config = {
            "mcpServers": {
                "tavily": {"command": "npx -y tavily-mcp@0.1.2"},
            }
        }
        (tmp_path / ".mcp.json").write_text(json.dumps(config), encoding="utf-8")

        cfg_res = mcp.check_mcp_configs(home_dir=tmp_path, project_dir=tmp_path)
        assert cfg_res.status == CheckStatus.PASS

        monkeypatch.setattr(shutil, "which", lambda name: None)
        bin_res = mcp.check_mcp_executables(home_dir=tmp_path, project_dir=tmp_path)
        assert bin_res.status == CheckStatus.WARNING
        assert "npx" in bin_res.details[0]

    def test_env_var_presence_and_secret_redaction(self, tmp_path, monkeypatch):
        config = {
            "mcpServers": {
                "tavily": {"command": "npx -y tavily-mcp@0.1.2"},
            }
        }
        (tmp_path / ".mcp.json").write_text(json.dumps(config), encoding="utf-8")

        monkeypatch.delenv("TAVILY_API_KEY", raising=False)
        missing_res = mcp.check_mcp_env_vars(home_dir=tmp_path, project_dir=tmp_path)
        assert missing_res.status == CheckStatus.WARNING
        assert "TAVILY_API_KEY: MISSING" in missing_res.details

        secret_value = "tvly-super-secret-value-99999"
        monkeypatch.setenv("TAVILY_API_KEY", secret_value)
        present_res = mcp.check_mcp_env_vars(home_dir=tmp_path, project_dir=tmp_path)
        assert present_res.status == CheckStatus.PASS
        assert "TAVILY_API_KEY: SET" in present_res.details
        assert secret_value not in json.dumps(present_res.to_dict())
