"""Claude Code integration diagnostics for SuperClaude Doctor 2.0."""

from __future__ import annotations

import json
import shutil
from pathlib import Path
from typing import List, Optional, Tuple

from superclaude.cli.install_commands import (
    list_available_agents,
    list_available_commands,
)

from .models import CheckResult, CheckStatus
from .security import is_broken_symlink, run_safe_command

CATEGORY = "integration"
SKILL_MANIFESTS = ("SKILL.md", "skill.md", "implementation.md")


def _default_claude_dir() -> Path:
    return Path.home() / ".claude"


def _package_root() -> Path:
    return Path(__file__).resolve().parent.parent.parent


def _repo_root() -> Optional[Path]:
    pkg_root = _package_root()
    if pkg_root.parent.name == "src":
        return pkg_root.parent.parent
    return None


def check_claude_cli() -> CheckResult:
    """Check whether the Claude Code CLI binary is available and runnable."""
    claude_bin = shutil.which("claude")
    if not claude_bin:
        return CheckResult(
            id="integration.claude_cli",
            name="Claude Code CLI",
            category=CATEGORY,
            status=CheckStatus.SKIPPED,
            message="Claude Code CLI ('claude') not found on PATH (optional)",
            remediation="Install Claude Code CLI if you use SuperClaude with Claude Code.",
            optional=True,
        )

    res = run_safe_command([claude_bin, "--version"], timeout=5.0)
    details = [f"Executable: {claude_bin}"]

    if res is None:
        return CheckResult(
            id="integration.claude_cli",
            name="Claude Code CLI",
            category=CATEGORY,
            status=CheckStatus.WARNING,
            message="Claude Code CLI found, but '--version' timed out or failed to run",
            details=details,
            remediation="Verify 'claude --version' runs cleanly in your terminal.",
            optional=True,
        )

    returncode, stdout, stderr = res
    if returncode != 0:
        if stderr.strip():
            details.append(f"Error: {stderr.strip().splitlines()[0]}")
        return CheckResult(
            id="integration.claude_cli",
            name="Claude Code CLI",
            category=CATEGORY,
            status=CheckStatus.WARNING,
            message=f"Claude Code CLI found, but '--version' exited with code {returncode}",
            details=details,
            remediation="Run 'claude --version' directly to inspect the CLI error.",
            optional=True,
        )

    if stdout.strip():
        details.append(f"Version: {stdout.strip().splitlines()[0]}")

    return CheckResult(
        id="integration.claude_cli",
        name="Claude Code CLI",
        category=CATEGORY,
        status=CheckStatus.PASS,
        message="Claude Code CLI is available",
        details=details,
        optional=True,
    )


def check_claude_directory(claude_dir: Optional[Path] = None) -> CheckResult:
    """Verify the ~/.claude configuration directory."""
    target = claude_dir or _default_claude_dir()

    if is_broken_symlink(target):
        return CheckResult(
            id="integration.claude_dir",
            name="Claude configuration directory",
            category=CATEGORY,
            status=CheckStatus.FAIL,
            message=f"Broken symlink at {target}",
            remediation=f"Remove or repair the broken symlink at {target}.",
            optional=True,
        )

    if not target.exists():
        return CheckResult(
            id="integration.claude_dir",
            name="Claude configuration directory",
            category=CATEGORY,
            status=CheckStatus.SKIPPED,
            message=f"{target} does not exist (optional)",
            remediation="Run 'superclaude install' after installing Claude Code.",
            optional=True,
        )

    if not target.is_dir():
        return CheckResult(
            id="integration.claude_dir",
            name="Claude configuration directory",
            category=CATEGORY,
            status=CheckStatus.FAIL,
            message=f"{target} exists but is not a directory",
            remediation=f"Replace {target} with a directory.",
            optional=True,
        )

    return CheckResult(
        id="integration.claude_dir",
        name="Claude configuration directory",
        category=CATEGORY,
        status=CheckStatus.PASS,
        message=f"Found Claude directory at {target}",
        details=[f"Path: {target}"],
        optional=True,
    )


def check_commands(claude_dir: Optional[Path] = None) -> CheckResult:
    """Check installed SuperClaude slash commands in ~/.claude/commands/sc."""
    base = claude_dir or _default_claude_dir()
    if not base.exists():
        return CheckResult(
            id="integration.commands",
            name="Slash commands",
            category=CATEGORY,
            status=CheckStatus.SKIPPED,
            message="Claude directory not present (optional)",
            optional=True,
        )

    commands_dir = base / "commands" / "sc"
    if is_broken_symlink(commands_dir):
        return CheckResult(
            id="integration.commands",
            name="Slash commands",
            category=CATEGORY,
            status=CheckStatus.FAIL,
            message=f"Broken symlink at {commands_dir}",
            optional=True,
        )

    if not commands_dir.exists():
        return CheckResult(
            id="integration.commands",
            name="Slash commands",
            category=CATEGORY,
            status=CheckStatus.WARNING,
            message="SuperClaude slash commands are not installed",
            details=[f"Expected directory: {commands_dir}"],
            remediation="Run 'superclaude install' to install slash commands.",
            optional=True,
        )

    try:
        installed = sorted(
            f.stem for f in commands_dir.glob("*.md") if f.stem != "README"
        )
        broken = [p.name for p in commands_dir.iterdir() if is_broken_symlink(p)]
    except PermissionError as exc:
        return CheckResult(
            id="integration.commands",
            name="Slash commands",
            category=CATEGORY,
            status=CheckStatus.FAIL,
            message=f"Permission denied reading {commands_dir}: {exc}",
            optional=True,
        )

    available = list_available_commands()
    missing = [cmd for cmd in available if cmd not in installed]

    details = [
        f"Installed: {len(installed)}/{len(available)} commands in {commands_dir}"
    ]
    if broken:
        details.append(f"Broken symlinks: {', '.join(broken)}")
    if missing:
        preview = ", ".join(missing[:5]) + ("..." if len(missing) > 5 else "")
        details.append(f"Missing ({len(missing)}): {preview}")

    if broken or not installed:
        return CheckResult(
            id="integration.commands",
            name="Slash commands",
            category=CATEGORY,
            status=CheckStatus.WARNING,
            message=f"{len(installed)}/{len(available)} slash commands installed",
            details=details,
            remediation="Run 'superclaude install --force' to restore commands.",
            optional=True,
        )

    if missing:
        return CheckResult(
            id="integration.commands",
            name="Slash commands",
            category=CATEGORY,
            status=CheckStatus.WARNING,
            message=f"{len(installed)}/{len(available)} slash commands installed ({len(missing)} missing)",
            details=details,
            remediation="Run 'superclaude update' to sync all commands.",
            optional=True,
        )

    return CheckResult(
        id="integration.commands",
        name="Slash commands",
        category=CATEGORY,
        status=CheckStatus.PASS,
        message=f"All {len(installed)} slash commands installed",
        details=details,
        optional=True,
    )


def _has_frontmatter_name(path: Path) -> bool:
    """Return True if markdown file has no frontmatter or defines 'name:'."""
    try:
        text = path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return False
    if not text.startswith("---"):
        return True
    parts = text.split("---", 2)
    if len(parts) < 3:
        return True
    return any(line.strip().startswith("name:") for line in parts[1].splitlines())


def check_agents(claude_dir: Optional[Path] = None) -> CheckResult:
    """Check installed SuperClaude agents in ~/.claude/agents."""
    base = claude_dir or _default_claude_dir()
    if not base.exists():
        return CheckResult(
            id="integration.agents",
            name="Agents",
            category=CATEGORY,
            status=CheckStatus.SKIPPED,
            message="Claude directory not present (optional)",
            optional=True,
        )

    agents_dir = base / "agents"
    if is_broken_symlink(agents_dir):
        return CheckResult(
            id="integration.agents",
            name="Agents",
            category=CATEGORY,
            status=CheckStatus.FAIL,
            message=f"Broken symlink at {agents_dir}",
            optional=True,
        )

    if not agents_dir.exists():
        return CheckResult(
            id="integration.agents",
            name="Agents",
            category=CATEGORY,
            status=CheckStatus.WARNING,
            message="SuperClaude agents are not installed",
            details=[f"Expected directory: {agents_dir}"],
            remediation="Run 'superclaude install' to install agents.",
            optional=True,
        )

    try:
        agent_files = [f for f in agents_dir.glob("*.md") if f.stem != "README"]
        broken = [p.name for p in agents_dir.iterdir() if is_broken_symlink(p)]
    except PermissionError as exc:
        return CheckResult(
            id="integration.agents",
            name="Agents",
            category=CATEGORY,
            status=CheckStatus.FAIL,
            message=f"Permission denied reading {agents_dir}: {exc}",
            optional=True,
        )

    installed = sorted(f.stem for f in agent_files)
    invalid_frontmatter = [f.name for f in agent_files if not _has_frontmatter_name(f)]
    available = list_available_agents()
    missing = [a for a in available if a not in installed]

    details = [f"Installed: {len(installed)}/{len(available)} agents in {agents_dir}"]
    if broken:
        details.append(f"Broken symlinks: {', '.join(broken)}")
    if invalid_frontmatter:
        details.append(f"Missing frontmatter 'name': {', '.join(invalid_frontmatter)}")

    if broken or invalid_frontmatter or missing:
        return CheckResult(
            id="integration.agents",
            name="Agents",
            category=CATEGORY,
            status=CheckStatus.WARNING,
            message=f"{len(installed)}/{len(available)} agents installed",
            details=details,
            remediation="Run 'superclaude update' to refresh agent definitions.",
            optional=True,
        )

    return CheckResult(
        id="integration.agents",
        name="Agents",
        category=CATEGORY,
        status=CheckStatus.PASS,
        message=f"All {len(installed)} agents installed",
        details=details,
        optional=True,
    )


def check_skills(claude_dir: Optional[Path] = None) -> CheckResult:
    """Check installed skills in ~/.claude/skills using SKILL.md and legacy manifests."""
    base = claude_dir or _default_claude_dir()
    skills_dir = base / "skills"

    if is_broken_symlink(skills_dir):
        return CheckResult(
            id="integration.skills",
            name="Skills installed",
            category=CATEGORY,
            status=CheckStatus.FAIL,
            message=f"Broken symlink at {skills_dir}",
            optional=True,
        )

    if not skills_dir.exists():
        return CheckResult(
            id="integration.skills",
            name="Skills installed",
            category=CATEGORY,
            status=CheckStatus.SKIPPED,
            message="No skills installed (optional)",
            details=[f"Checked: {skills_dir}"],
            optional=True,
        )

    skills: List[str] = []
    broken: List[str] = []
    try:
        for item in sorted(skills_dir.iterdir()):
            if is_broken_symlink(item):
                broken.append(item.name)
                continue
            if item.is_dir() and any(
                (item / manifest).exists() for manifest in SKILL_MANIFESTS
            ):
                skills.append(item.name)
    except PermissionError as exc:
        return CheckResult(
            id="integration.skills",
            name="Skills installed",
            category=CATEGORY,
            status=CheckStatus.FAIL,
            message=f"Permission denied reading {skills_dir}: {exc}",
            optional=True,
        )

    if broken:
        return CheckResult(
            id="integration.skills",
            name="Skills installed",
            category=CATEGORY,
            status=CheckStatus.WARNING,
            message=f"Found {len(skills)} skill(s) and {len(broken)} broken symlink(s)",
            details=[
                f"Skills: {', '.join(skills) if skills else 'none'}",
                f"Broken symlinks: {', '.join(broken)}",
            ],
            remediation=f"Remove broken symlinks in {skills_dir}.",
            optional=True,
        )

    if skills:
        return CheckResult(
            id="integration.skills",
            name="Skills installed",
            category=CATEGORY,
            status=CheckStatus.PASS,
            message=f"{len(skills)} skill(s) installed: {', '.join(skills)}",
            details=[f"Path: {skills_dir}", f"Skills: {', '.join(skills)}"],
            optional=True,
        )

    return CheckResult(
        id="integration.skills",
        name="Skills installed",
        category=CATEGORY,
        status=CheckStatus.SKIPPED,
        message="No skills installed (optional)",
        details=[f"Checked: {skills_dir}"],
        optional=True,
    )


def _validate_json_file(path: Path) -> Tuple[bool, str]:
    """Validate that a JSON file is readable, valid UTF-8, and matches expected schema."""
    try:
        raw = path.read_text(encoding="utf-8")
        data = json.loads(raw)
    except UnicodeDecodeError as exc:
        return (
            False,
            f"Invalid UTF-8 encoding in {path} (byte {exc.start}): {exc.reason}",
        )
    except json.JSONDecodeError as exc:
        return (
            False,
            f"Invalid JSON in {path} (line {exc.lineno}, col {exc.colno}): {exc.msg}",
        )
    except OSError as exc:
        return False, f"Cannot read {path}: {exc}"

    if not isinstance(data, dict):
        return False, f"Expected top-level JSON object in {path}"

    if path.name == "plugin.json":
        name = data.get("name")
        if not isinstance(name, str) or not name.strip():
            return False, f"Missing or invalid required field 'name' in {path}"
        if "version" in data and not isinstance(data["version"], str):
            return False, f"Invalid non-string 'version' field in {path}"

    if path.name == "hooks.json":
        hooks_obj = data.get("hooks")
        if not isinstance(hooks_obj, dict):
            return False, f"Expected 'hooks' object in {path}"

    return True, f"Valid manifest: {path}"


def check_config_manifests(
    claude_dir: Optional[Path] = None,
    repo_root: Optional[Path] = None,
) -> CheckResult:
    """Validate Claude settings.json, hooks.json, and plugin.json if present."""
    base = claude_dir or _default_claude_dir()
    root = repo_root if repo_root is not None else _repo_root()
    pkg_root = _package_root()

    candidates: List[Path] = [
        base / "settings.json",
        pkg_root / "hooks" / "hooks.json",
    ]
    if root is not None:
        candidates.append(
            root / "plugins" / "superclaude" / ".claude-plugin" / "plugin.json"
        )
        candidates.append(root / "plugins" / "superclaude" / "hooks" / "hooks.json")

    checked: List[str] = []
    errors: List[str] = []

    for path in candidates:
        if is_broken_symlink(path):
            errors.append(f"Broken symlink: {path}")
            continue
        if not path.exists():
            continue
        ok, msg = _validate_json_file(path)
        if ok:
            checked.append(msg)
        else:
            errors.append(msg)

    if errors:
        return CheckResult(
            id="integration.manifests",
            name="Claude & plugin manifests",
            category=CATEGORY,
            status=CheckStatus.FAIL,
            message=f"{len(errors)} manifest/configuration error(s) detected",
            details=errors + checked,
            remediation="Fix the malformed JSON file(s) listed in details.",
            optional=True,
        )

    if not checked:
        return CheckResult(
            id="integration.manifests",
            name="Claude & plugin manifests",
            category=CATEGORY,
            status=CheckStatus.SKIPPED,
            message="No Claude settings or plugin manifests found to validate",
            optional=True,
        )

    return CheckResult(
        id="integration.manifests",
        name="Claude & plugin manifests",
        category=CATEGORY,
        status=CheckStatus.PASS,
        message=f"Validated {len(checked)} configuration/manifest file(s)",
        details=checked,
        optional=True,
    )


def run_integration_checks(
    claude_dir: Optional[Path] = None,
    repo_root: Optional[Path] = None,
) -> List[CheckResult]:
    """Run all Claude Code integration diagnostic checks."""
    return [
        check_claude_cli(),
        check_claude_directory(claude_dir=claude_dir),
        check_commands(claude_dir=claude_dir),
        check_agents(claude_dir=claude_dir),
        check_skills(claude_dir=claude_dir),
        check_config_manifests(claude_dir=claude_dir, repo_root=repo_root),
    ]
