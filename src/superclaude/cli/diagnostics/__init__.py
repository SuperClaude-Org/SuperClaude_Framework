"""Modular diagnostics engine for SuperClaude Doctor 2.0."""

from __future__ import annotations

from pathlib import Path
from typing import List, Optional

from superclaude import __version__

from .environment import run_environment_checks
from .installation import run_installation_checks
from .integration import run_integration_checks
from .mcp import run_mcp_checks
from .models import CheckResult, CheckStatus, DiagnosticReport

ALL_CATEGORIES = ("installation", "environment", "integration", "mcp")


def run_diagnostics(
    category: Optional[str] = None,
    claude_dir: Optional[Path] = None,
    home_dir: Optional[Path] = None,
    project_dir: Optional[Path] = None,
    repo_root: Optional[Path] = None,
) -> DiagnosticReport:
    """
    Execute SuperClaude diagnostic checks.

    Args:
        category: Optional category filter (installation, environment, integration, mcp).
        claude_dir: Override ~/.claude path (primarily for testing).
        home_dir: Override home directory for MCP discovery (primarily for testing).
        project_dir: Override project directory for MCP discovery (primarily for testing).
        repo_root: Override repository root for plugin manifest checks.

    Returns:
        DiagnosticReport containing all executed checks.
    """
    selected = category.lower() if category else None
    if selected is not None and selected not in ALL_CATEGORIES:
        raise ValueError(
            f"Unknown diagnostic category '{category}'. "
            f"Choose from: {', '.join(ALL_CATEGORIES)}"
        )

    checks: List[CheckResult] = []
    if selected in (None, "installation"):
        checks.extend(run_installation_checks())
    if selected in (None, "environment"):
        checks.extend(run_environment_checks(claude_dir=claude_dir))
    if selected in (None, "integration"):
        checks.extend(
            run_integration_checks(claude_dir=claude_dir, repo_root=repo_root)
        )
    if selected in (None, "mcp"):
        checks.extend(run_mcp_checks(home_dir=home_dir, project_dir=project_dir))

    return DiagnosticReport(checks=checks, version=__version__)


__all__ = [
    "ALL_CATEGORIES",
    "CheckResult",
    "CheckStatus",
    "DiagnosticReport",
    "run_diagnostics",
]
