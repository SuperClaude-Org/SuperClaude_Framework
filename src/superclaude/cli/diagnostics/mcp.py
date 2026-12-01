"""Read-only MCP diagnostics for SuperClaude Doctor 2.0."""

from __future__ import annotations

import json
import os
import shutil
from pathlib import Path
from typing import Any, Dict, List, Optional, Set, Tuple

from superclaude.cli.install_mcp import MCP_SERVERS

from .models import CheckResult, CheckStatus
from .security import env_var_status, is_broken_symlink, redact_secrets

CATEGORY = "mcp"


def _discover_mcp_config_paths(
    home_dir: Optional[Path] = None,
    project_dir: Optional[Path] = None,
) -> List[Path]:
    """Return candidate MCP configuration paths without mutating anything."""
    home = home_dir or Path.home()
    cwd = project_dir or Path.cwd()
    return [
        home / ".claude.json",
        cwd / ".mcp.json",
        home / ".superclaude" / "airis-mcp-gateway" / "mcp-config.json",
    ]


def _load_mcp_configs(
    paths: List[Path],
) -> Tuple[Dict[str, Dict[str, Any]], List[str], List[str]]:
    """
    Parse existing MCP config files safely.

    Returns (servers_by_name, valid_files, errors).
    """
    servers: Dict[str, Dict[str, Any]] = {}
    valid_files: List[str] = []
    errors: List[str] = []

    for path in paths:
        if is_broken_symlink(path):
            errors.append(f"Broken symlink: {path}")
            continue
        if not path.exists():
            continue

        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except UnicodeDecodeError as exc:
            errors.append(
                f"Invalid UTF-8 encoding in {path} (byte {exc.start}): {exc.reason}"
            )
            continue
        except json.JSONDecodeError as exc:
            errors.append(
                f"Invalid JSON in {path} (line {exc.lineno}, col {exc.colno}): {exc.msg}"
            )
            continue
        except OSError as exc:
            errors.append(f"Cannot read {path}: {redact_secrets(str(exc))}")
            continue

        if not isinstance(data, dict):
            errors.append(f"Expected JSON object in {path}")
            continue

        mcp_servers = data.get("mcpServers")
        if mcp_servers is not None and not isinstance(mcp_servers, dict):
            errors.append(f"'mcpServers' must be an object in {path}")
            continue

        valid_files.append(str(path))
        if isinstance(mcp_servers, dict):
            for name, cfg in mcp_servers.items():
                if isinstance(cfg, dict):
                    servers[name] = cfg
                else:
                    errors.append(f"Server '{name}' in {path} must be a JSON object")

    return servers, valid_files, errors


def check_mcp_configs(
    home_dir: Optional[Path] = None,
    project_dir: Optional[Path] = None,
) -> CheckResult:
    """Validate syntax and structure of discovered MCP configuration files."""
    paths = _discover_mcp_config_paths(home_dir=home_dir, project_dir=project_dir)
    servers, valid_files, errors = _load_mcp_configs(paths)

    if errors:
        return CheckResult(
            id="mcp.configs",
            name="MCP configuration files",
            category=CATEGORY,
            status=CheckStatus.FAIL,
            message=f"{len(errors)} MCP configuration error(s) found",
            details=errors + [f"Valid: {f}" for f in valid_files],
            remediation="Fix the malformed MCP JSON configuration file(s).",
            optional=True,
        )

    if not valid_files:
        return CheckResult(
            id="mcp.configs",
            name="MCP configuration files",
            category=CATEGORY,
            status=CheckStatus.SKIPPED,
            message="No MCP configuration files found (optional)",
            optional=True,
        )

    return CheckResult(
        id="mcp.configs",
        name="MCP configuration files",
        category=CATEGORY,
        status=CheckStatus.PASS,
        message=f"Validated {len(valid_files)} MCP config(s) with {len(servers)} server(s)",
        details=[f"Config: {f}" for f in valid_files],
        optional=True,
    )


def _extract_command_binary(server_cfg: Dict[str, Any]) -> Optional[str]:
    """Extract executable from MCP server config without shell splitting."""
    cmd = server_cfg.get("command")
    if not cmd or not isinstance(cmd, str):
        return None
    stripped = cmd.strip()
    if len(stripped) >= 2 and stripped[0] == '"' and stripped[-1] == '"':
        stripped = stripped[1:-1]
    return stripped or None


def _resolve_executable(binary: str) -> Optional[str]:
    """Resolve executable via PATH or direct filesystem path without executing it."""
    resolved = shutil.which(binary)
    if resolved:
        return resolved

    if os.path.isabs(binary) or "/" in binary or "\\" in binary:
        candidate = Path(binary)
        try:
            if candidate.is_file() and (
                os.name == "nt" or os.access(candidate, os.X_OK)
            ):
                return str(candidate)
        except OSError:
            return None
    return None


def check_mcp_executables(
    home_dir: Optional[Path] = None,
    project_dir: Optional[Path] = None,
) -> CheckResult:
    """Verify that executables referenced by configured MCP servers exist on PATH."""
    paths = _discover_mcp_config_paths(home_dir=home_dir, project_dir=project_dir)
    servers, valid_files, errors = _load_mcp_configs(paths)

    if errors and not servers:
        return CheckResult(
            id="mcp.executables",
            name="MCP server executables",
            category=CATEGORY,
            status=CheckStatus.SKIPPED,
            message="Skipped due to MCP configuration parse errors",
            optional=True,
        )

    if not servers:
        return CheckResult(
            id="mcp.executables",
            name="MCP server executables",
            category=CATEGORY,
            status=CheckStatus.SKIPPED,
            message="No MCP servers configured (optional)",
            optional=True,
        )

    missing: List[str] = []
    checked: List[str] = []

    for name, cfg in sorted(servers.items()):
        binary = _extract_command_binary(cfg)
        if not binary:
            continue
        resolved = _resolve_executable(binary)
        if resolved:
            checked.append(f"{name}: {binary} -> {resolved}")
        else:
            missing.append(f"{name}: missing '{binary}'")

    if missing:
        return CheckResult(
            id="mcp.executables",
            name="MCP server executables",
            category=CATEGORY,
            status=CheckStatus.WARNING,
            message=f"{len(missing)} configured MCP executable(s) not found on PATH",
            details=missing + checked,
            remediation="Install missing MCP runtime binaries (e.g. Node.js/npx, uv/uvx, or Docker).",
            optional=True,
        )

    if not checked:
        return CheckResult(
            id="mcp.executables",
            name="MCP server executables",
            category=CATEGORY,
            status=CheckStatus.SKIPPED,
            message="No stdio command executables to verify",
            optional=True,
        )

    return CheckResult(
        id="mcp.executables",
        name="MCP server executables",
        category=CATEGORY,
        status=CheckStatus.PASS,
        message=f"All {len(checked)} MCP server executable(s) found on PATH",
        details=checked,
        optional=True,
    )


def check_mcp_env_vars(
    home_dir: Optional[Path] = None,
    project_dir: Optional[Path] = None,
) -> CheckResult:
    """Check presence of API key env vars for configured MCP servers without exposing values."""
    paths = _discover_mcp_config_paths(home_dir=home_dir, project_dir=project_dir)
    servers, _, _ = _load_mcp_configs(paths)

    if not servers:
        return CheckResult(
            id="mcp.env_vars",
            name="MCP environment variables",
            category=CATEGORY,
            status=CheckStatus.SKIPPED,
            message="No MCP servers configured (optional)",
            optional=True,
        )

    required_vars: Set[str] = set()
    for name in servers:
        spec = MCP_SERVERS.get(name)
        if spec:
            env_var = spec.get("api_key_env")
            if isinstance(env_var, str) and env_var.strip():
                required_vars.add(env_var)

    if not required_vars:
        return CheckResult(
            id="mcp.env_vars",
            name="MCP environment variables",
            category=CATEGORY,
            status=CheckStatus.PASS,
            message="Configured MCP servers require no API key environment variables",
            details=["Status: NOT REQUIRED"],
            optional=True,
        )

    statuses: List[str] = []
    missing_vars: List[str] = []
    for var in sorted(required_vars):
        state = env_var_status(var, required=True)
        statuses.append(f"{var}: {state}")
        if state == "MISSING":
            missing_vars.append(var)

    if missing_vars:
        return CheckResult(
            id="mcp.env_vars",
            name="MCP environment variables",
            category=CATEGORY,
            status=CheckStatus.WARNING,
            message=f"{len(missing_vars)} MCP API key variable(s) not set: {', '.join(missing_vars)}",
            details=statuses,
            remediation="Export the missing API key environment variables in your shell profile.",
            optional=True,
        )

    return CheckResult(
        id="mcp.env_vars",
        name="MCP environment variables",
        category=CATEGORY,
        status=CheckStatus.PASS,
        message=f"All {len(required_vars)} required MCP environment variable(s) are SET",
        details=statuses,
        optional=True,
    )


def run_mcp_checks(
    home_dir: Optional[Path] = None,
    project_dir: Optional[Path] = None,
) -> List[CheckResult]:
    """Run all MCP diagnostic checks."""
    return [
        check_mcp_configs(home_dir=home_dir, project_dir=project_dir),
        check_mcp_executables(home_dir=home_dir, project_dir=project_dir),
        check_mcp_env_vars(home_dir=home_dir, project_dir=project_dir),
    ]
