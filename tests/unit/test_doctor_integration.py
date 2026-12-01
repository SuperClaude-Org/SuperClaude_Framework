"""Unit tests for Doctor 2.0 Claude Code integration diagnostics."""

from __future__ import annotations

import json
import shutil
from pathlib import Path

from superclaude.cli.diagnostics import integration
from superclaude.cli.diagnostics.models import CheckStatus


class TestClaudeCliAndDir:
    def test_missing_claude_cli_skips(self, monkeypatch):
        monkeypatch.setattr(shutil, "which", lambda name: None)
        res = integration.check_claude_cli()
        assert res.status == CheckStatus.SKIPPED
        assert res.optional is True

    def test_claude_cli_succeeds(self, monkeypatch):
        monkeypatch.setattr(shutil, "which", lambda name: "/usr/bin/claude")
        monkeypatch.setattr(
            integration, "run_safe_command", lambda cmd, timeout=5.0: (0, "1.2.3", "")
        )
        res = integration.check_claude_cli()
        assert res.status == CheckStatus.PASS
        assert any("1.2.3" in d for d in res.details)

    def test_claude_cli_nonzero_exit_warns(self, monkeypatch):
        monkeypatch.setattr(shutil, "which", lambda name: "/usr/bin/claude")
        monkeypatch.setattr(
            integration,
            "run_safe_command",
            lambda cmd, timeout=5.0: (2, "", "bad flag"),
        )
        res = integration.check_claude_cli()
        assert res.status == CheckStatus.WARNING
        assert res.optional is True

    def test_claude_cli_timeout_warns(self, monkeypatch):
        monkeypatch.setattr(shutil, "which", lambda name: "/usr/bin/claude")
        monkeypatch.setattr(
            integration, "run_safe_command", lambda cmd, timeout=5.0: None
        )
        res = integration.check_claude_cli()
        assert res.status == CheckStatus.WARNING
        assert res.optional is True

    def test_missing_claude_directory_skips(self, tmp_path):
        res = integration.check_claude_directory(claude_dir=tmp_path / ".claude")
        assert res.status == CheckStatus.SKIPPED
        assert res.optional is True

    def test_broken_symlink_claude_dir_fails_optional(self, tmp_path, monkeypatch):
        claude_dir = tmp_path / ".claude"
        monkeypatch.setattr(
            integration,
            "is_broken_symlink",
            lambda p: p == claude_dir,
        )
        res = integration.check_claude_directory(claude_dir=claude_dir)
        assert res.status == CheckStatus.FAIL
        assert res.optional is True


class TestCommandsAndAgents:
    def test_missing_commands_dir_warns(self, tmp_path):
        claude_dir = tmp_path / ".claude"
        claude_dir.mkdir()
        res = integration.check_commands(claude_dir=claude_dir)
        assert res.status == CheckStatus.WARNING
        assert res.optional is True

    def test_missing_agents_dir_warns(self, tmp_path):
        claude_dir = tmp_path / ".claude"
        claude_dir.mkdir()
        res = integration.check_agents(claude_dir=claude_dir)
        assert res.status == CheckStatus.WARNING
        assert res.optional is True

    def test_agent_missing_frontmatter_name_warns(self, tmp_path, monkeypatch):
        claude_dir = tmp_path / ".claude"
        agents_dir = claude_dir / "agents"
        agents_dir.mkdir(parents=True)
        (agents_dir / "bad-agent.md").write_text(
            "---\ndescription: no name\n---\n# Body\n", encoding="utf-8"
        )
        monkeypatch.setattr(integration, "list_available_agents", lambda: ["bad-agent"])
        res = integration.check_agents(claude_dir=claude_dir)
        assert res.status == CheckStatus.WARNING
        assert any("Missing frontmatter 'name'" in d for d in res.details)


class TestSkillsDiscovery:
    def test_valid_skill_md_and_legacy_implementation_md(self, tmp_path):
        claude_dir = tmp_path / ".claude"
        skills_dir = claude_dir / "skills"
        (skills_dir / "confidence-check").mkdir(parents=True)
        (skills_dir / "confidence-check" / "SKILL.md").write_text(
            "# Skill", encoding="utf-8"
        )
        (skills_dir / "legacy-skill").mkdir(parents=True)
        (skills_dir / "legacy-skill" / "implementation.md").write_text(
            "# Legacy", encoding="utf-8"
        )

        res = integration.check_skills(claude_dir=claude_dir)
        assert res.status == CheckStatus.PASS
        assert "confidence-check" in res.message
        assert "legacy-skill" in res.message

    def test_skills_permission_error(self, tmp_path, monkeypatch):
        claude_dir = tmp_path / ".claude"
        skills_dir = claude_dir / "skills"
        skills_dir.mkdir(parents=True)

        orig_iterdir = Path.iterdir

        def fake_iterdir(self):
            if self == skills_dir:
                raise PermissionError("denied")
            return orig_iterdir(self)

        monkeypatch.setattr(Path, "iterdir", fake_iterdir)
        res = integration.check_skills(claude_dir=claude_dir)
        assert res.status == CheckStatus.FAIL
        assert res.optional is True


class TestConfigManifests:
    def test_invalid_settings_json_fails(self, tmp_path):
        claude_dir = tmp_path / ".claude"
        claude_dir.mkdir()
        (claude_dir / "settings.json").write_text("{bad json", encoding="utf-8")

        res = integration.check_config_manifests(
            claude_dir=claude_dir, repo_root=tmp_path
        )
        assert res.status == CheckStatus.FAIL
        assert any("settings.json" in d for d in res.details)

    def test_invalid_plugin_and_hooks_json_fails(self, tmp_path):
        claude_dir = tmp_path / ".claude"
        claude_dir.mkdir()
        (claude_dir / "settings.json").write_text(json.dumps({}), encoding="utf-8")

        plugin_dir = tmp_path / "plugins" / "superclaude" / ".claude-plugin"
        plugin_dir.mkdir(parents=True)
        (plugin_dir / "plugin.json").write_text("{invalid", encoding="utf-8")

        hooks_dir = tmp_path / "plugins" / "superclaude" / "hooks"
        hooks_dir.mkdir(parents=True)
        (hooks_dir / "hooks.json").write_text("{invalid", encoding="utf-8")

        res = integration.check_config_manifests(
            claude_dir=claude_dir, repo_root=tmp_path
        )
        assert res.status == CheckStatus.FAIL
        assert any("plugin.json" in d for d in res.details)
        assert any("hooks.json" in d for d in res.details)

    def test_invalid_utf8_settings_and_manifests_fail_safely(self, tmp_path):
        claude_dir = tmp_path / ".claude"
        claude_dir.mkdir()
        (claude_dir / "settings.json").write_bytes(b"\xff\xfe\xfd")

        plugin_dir = tmp_path / "plugins" / "superclaude" / ".claude-plugin"
        plugin_dir.mkdir(parents=True)
        (plugin_dir / "plugin.json").write_bytes(b"\x80\x81")

        hooks_dir = tmp_path / "plugins" / "superclaude" / "hooks"
        hooks_dir.mkdir(parents=True)
        (hooks_dir / "hooks.json").write_bytes(b"\xff")

        res = integration.check_config_manifests(
            claude_dir=claude_dir, repo_root=tmp_path
        )
        assert res.status == CheckStatus.FAIL
        assert any("Invalid UTF-8" in d for d in res.details)

    def test_manifest_semantic_schema_checks(self, tmp_path):
        claude_dir = tmp_path / ".claude"
        claude_dir.mkdir()
        (claude_dir / "settings.json").write_text(json.dumps({}), encoding="utf-8")

        plugin_dir = tmp_path / "plugins" / "superclaude" / ".claude-plugin"
        plugin_dir.mkdir(parents=True)
        (plugin_dir / "plugin.json").write_text(
            json.dumps({"description": "missing name and version"}), encoding="utf-8"
        )

        hooks_dir = tmp_path / "plugins" / "superclaude" / "hooks"
        hooks_dir.mkdir(parents=True)
        (hooks_dir / "hooks.json").write_text(
            json.dumps({"hooks": []}), encoding="utf-8"
        )

        res = integration.check_config_manifests(
            claude_dir=claude_dir, repo_root=tmp_path
        )
        assert res.status == CheckStatus.FAIL
        assert any("Missing or invalid required field 'name'" in d for d in res.details)
        assert any("Expected 'hooks' object" in d for d in res.details)

    def test_plugin_json_name_only_and_with_version_pass(self, tmp_path):
        plugin_dir = tmp_path / "plugins" / "superclaude" / ".claude-plugin"
        plugin_dir.mkdir(parents=True)

        (plugin_dir / "plugin.json").write_text(
            json.dumps({"name": "superclaude"}), encoding="utf-8"
        )
        res1 = integration.check_config_manifests(
            claude_dir=tmp_path / "no-claude", repo_root=tmp_path
        )
        assert res1.status == CheckStatus.PASS

        (plugin_dir / "plugin.json").write_text(
            json.dumps({"name": "superclaude", "version": "4.3.1"}), encoding="utf-8"
        )
        res2 = integration.check_config_manifests(
            claude_dir=tmp_path / "no-claude", repo_root=tmp_path
        )
        assert res2.status == CheckStatus.PASS

    def test_plugin_json_invalid_name_and_version_types_fail(self, tmp_path):
        plugin_dir = tmp_path / "plugins" / "superclaude" / ".claude-plugin"
        plugin_dir.mkdir(parents=True)

        for payload in (
            {"name": ""},
            {"name": 123},
            {"name": "superclaude", "version": 431},
        ):
            (plugin_dir / "plugin.json").write_text(
                json.dumps(payload), encoding="utf-8"
            )
            res = integration.check_config_manifests(
                claude_dir=tmp_path / "no-claude", repo_root=tmp_path
            )
            assert res.status == CheckStatus.FAIL
