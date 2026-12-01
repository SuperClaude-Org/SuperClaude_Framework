"""Environment diagnostics for SuperClaude Doctor 2.0."""

from __future__ import annotations

import os
import platform
import shutil
import sys
from pathlib import Path
from typing import Dict, List, Optional

from .models import CheckResult, CheckStatus

CATEGORY = "environment"
TOOLS_TO_CHECK = ("uv", "git", "node", "npx", "uvx", "docker")


def check_os_environment() -> CheckResult:
    """Inspect OS, architecture, Python runtime, and PATH availability."""
    path_env = os.environ.get("PATH", "")
    path_entries = [p for p in path_env.split(os.pathsep) if p] if path_env else []

    details = [
        f"OS: {platform.system()} {platform.release()} ({platform.machine()})",
        f"Python: {platform.python_version()} ({sys.executable})",
        f"PATH entries: {len(path_entries)}",
    ]

    if not path_entries:
        return CheckResult(
            id="env.os",
            name="Operating system & PATH",
            category=CATEGORY,
            status=CheckStatus.WARNING,
            message="PATH environment variable is empty",
            details=details,
            remediation="Ensure system PATH is configured in your shell environment.",
        )

    return CheckResult(
        id="env.os",
        name="Operating system & PATH",
        category=CATEGORY,
        status=CheckStatus.PASS,
        message=f"{platform.system()} ({platform.machine()}) environment ready",
        details=details,
    )


def check_tools_availability() -> CheckResult:
    """Check availability of common development and MCP runtime tools."""
    found: Dict[str, str] = {}
    missing: List[str] = []

    for tool in TOOLS_TO_CHECK:
        resolved = shutil.which(tool)
        if resolved:
            found[tool] = resolved
        else:
            missing.append(tool)

    details = [f"{name}: {path}" for name, path in found.items()]
    if missing:
        details.append(f"Not on PATH: {', '.join(missing)}")

    if "uv" not in found:
        return CheckResult(
            id="env.tools",
            name="Developer tools",
            category=CATEGORY,
            status=CheckStatus.WARNING,
            message=f"Found {len(found)}/{len(TOOLS_TO_CHECK)} tools ('uv' not found on PATH)",
            details=details,
            remediation="Install uv (https://docs.astral.sh/uv/) for recommended SuperClaude workflows.",
            optional=True,
        )

    return CheckResult(
        id="env.tools",
        name="Developer tools",
        category=CATEGORY,
        status=CheckStatus.PASS,
        message=f"Found {len(found)}/{len(TOOLS_TO_CHECK)} tools on PATH",
        details=details,
        optional=True,
    )


def check_claude_permissions(claude_dir: Optional[Path] = None) -> CheckResult:
    """Check read/write permissions on ~/.claude if it exists."""
    target = claude_dir or (Path.home() / ".claude")

    if not target.exists():
        return CheckResult(
            id="env.permissions",
            name="Claude directory permissions",
            category=CATEGORY,
            status=CheckStatus.SKIPPED,
            message=f"{target} does not exist (optional)",
            optional=True,
        )

    readable = os.access(target, os.R_OK)
    writable = os.access(target, os.W_OK)

    if readable and writable:
        return CheckResult(
            id="env.permissions",
            name="Claude directory permissions",
            category=CATEGORY,
            status=CheckStatus.PASS,
            message=f"{target} is readable and writable",
            details=[f"Path: {target}"],
            optional=True,
        )

    return CheckResult(
        id="env.permissions",
        name="Claude directory permissions",
        category=CATEGORY,
        status=CheckStatus.FAIL,
        message=f"Insufficient permissions on {target} (read={readable}, write={writable})",
        details=[f"Path: {target}"],
        remediation=f"Check filesystem ownership and permissions for {target}.",
        optional=True,
    )


def run_environment_checks(claude_dir: Optional[Path] = None) -> List[CheckResult]:
    """Run all environment diagnostic checks."""
    return [
        check_os_environment(),
        check_tools_availability(),
        check_claude_permissions(claude_dir=claude_dir),
    ]
