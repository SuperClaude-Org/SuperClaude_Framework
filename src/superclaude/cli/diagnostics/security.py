"""Security and safety utilities for read-only diagnostics."""

from __future__ import annotations

import os
import re
import subprocess
from pathlib import Path
from typing import Optional, Sequence, Tuple

_SECRET_PATTERNS = [
    re.compile(r"(Bearer\s+)[A-Za-z0-9\-._~+/]+=*", re.IGNORECASE),
    re.compile(
        r"([\"']?(?:api[_-]?key|auth[_-]?token|access[_-]?token|token|secret|password|passwd)[\"']?"
        r"\s*[=:]\s*[\"']?)([^\s,;}\"'\]\)]+)([\"']?)",
        re.IGNORECASE,
    ),
    re.compile(
        r"\b(sk-(?:ant-|proj-)?[A-Za-z0-9\-_]{12,}"
        r"|(?:ghp|gho|ghu|ghs)_[A-Za-z0-9_]{10,}"
        r"|github_pat_[A-Za-z0-9_]{10,}"
        r"|tvly-[A-Za-z0-9\-_]{8,})\b"
    ),
]


def redact_secrets(text: str) -> str:
    """Redact credential-like substrings from diagnostic messages."""
    if not text:
        return text

    redacted = text
    redacted = _SECRET_PATTERNS[0].sub(r"\1[REDACTED]", redacted)
    redacted = _SECRET_PATTERNS[1].sub(r"\1[REDACTED]\3", redacted)
    redacted = _SECRET_PATTERNS[2].sub("[REDACTED]", redacted)
    return redacted


def env_var_status(var_name: Optional[str], required: bool = True) -> str:
    """Return environment variable presence state without exposing its value."""
    if not var_name:
        return "NOT REQUIRED"
    if not isinstance(var_name, str) or not var_name.strip():
        return "UNKNOWN"
    value = os.environ.get(var_name)
    if value is not None and value != "":
        return "SET"
    return "MISSING" if required else "NOT REQUIRED"


def is_broken_symlink(path: Path) -> bool:
    """Return True if path is a symlink whose target does not exist."""
    try:
        return path.is_symlink() and not path.exists()
    except OSError:
        return False


def safe_resolve_within(base_dir: Path, target: Path) -> Optional[Path]:
    """Resolve target and ensure it remains within base_dir."""
    try:
        resolved_base = base_dir.resolve()
        resolved_target = (
            (base_dir / target).resolve()
            if not target.is_absolute()
            else target.resolve()
        )
        resolved_target.relative_to(resolved_base)
        return resolved_target
    except (OSError, ValueError):
        return None


def run_safe_command(
    cmd: Sequence[str], timeout: float = 5.0
) -> Optional[Tuple[int, str, str]]:
    """
    Execute a command safely without shell=True and with a strict timeout.

    Returns (returncode, stdout, stderr) or None if the executable is missing,
    times out, or cannot be launched.
    """
    if not cmd:
        return None

    try:
        completed = subprocess.run(
            list(cmd),
            shell=False,
            capture_output=True,
            text=True,
            timeout=timeout,
            encoding="utf-8",
            errors="replace",
        )
        return (
            completed.returncode,
            redact_secrets(completed.stdout or ""),
            redact_secrets(completed.stderr or ""),
        )
    except (FileNotFoundError, subprocess.TimeoutExpired, OSError):
        return None
