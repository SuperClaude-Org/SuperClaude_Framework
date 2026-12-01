"""Installation diagnostics for SuperClaude Doctor 2.0."""

from __future__ import annotations

import importlib
import importlib.metadata
import importlib.util
import json
import re
import sys
from pathlib import Path
from typing import Any, List, Optional

from .models import CheckResult, CheckStatus
from .security import redact_secrets

tomllib: Optional[Any] = None
if sys.version_info >= (3, 11):
    tomllib = importlib.import_module("tomllib")
else:  # pragma: no cover - Python 3.10 fallback
    try:
        tomllib = importlib.import_module("tomli")
    except ImportError:
        tomllib = None

CATEGORY = "installation"
MIN_PYTHON = (3, 10)
REQUIRED_DEPENDENCIES = ("pytest", "click", "rich")
EXPECTED_PYTEST_EP_NAME = "superclaude"
EXPECTED_PYTEST_EP_TARGET = "superclaude.pytest_plugin"


def check_python_version() -> CheckResult:
    """Verify the active Python interpreter meets >= 3.10."""
    current = sys.version_info[:3]
    version_str = f"{current[0]}.{current[1]}.{current[2]}"
    if current >= MIN_PYTHON:
        return CheckResult(
            id="install.python_version",
            name="Python version",
            category=CATEGORY,
            status=CheckStatus.PASS,
            message=f"Python {version_str} is supported (>= 3.10)",
            details=[f"Executable: {sys.executable}"],
        )
    return CheckResult(
        id="install.python_version",
        name="Python version",
        category=CATEGORY,
        status=CheckStatus.FAIL,
        message=f"Python {version_str} is unsupported (requires >= 3.10)",
        details=[f"Executable: {sys.executable}"],
        remediation="Install Python 3.10 or newer and recreate the environment with uv.",
    )


def _detect_install_mode(dist: importlib.metadata.Distribution) -> str:
    """Determine whether a distribution is editable or standard."""
    try:
        direct_url_raw = dist.read_text("direct_url.json")
    except OSError:
        direct_url_raw = None

    if direct_url_raw:
        try:
            data = json.loads(direct_url_raw)
            if isinstance(data, dict) and data.get("dir_info", {}).get("editable"):
                return "editable"
        except json.JSONDecodeError:
            pass
    return "standard"


def _is_verified_source_checkout(pkg_dir: Optional[Path]) -> bool:
    """Return True if pkg_dir is inside a verified SuperClaude_Framework src/ tree."""
    if pkg_dir is None:
        return False
    try:
        resolved_pkg = pkg_dir.resolve()
        if resolved_pkg.name != "superclaude" or resolved_pkg.parent.name != "src":
            return False
        repo_root = resolved_pkg.parent.parent
        pyproject = repo_root / "pyproject.toml"
        if not pyproject.is_file():
            return False
        raw = pyproject.read_text(encoding="utf-8")
        if tomllib is not None:
            data = tomllib.loads(raw)
            project = data.get("project") if isinstance(data, dict) else None
            project_name = project.get("name") if isinstance(project, dict) else None
            return isinstance(project_name, str) and project_name == "superclaude"
        return bool(re.search(r'(?m)^name\s*=\s*["\']superclaude["\']', raw))
    except (OSError, UnicodeDecodeError, ValueError):
        return False


def check_package_installation() -> CheckResult:
    """Verify superclaude is importable and classify its installation mode."""
    try:
        pkg = importlib.import_module("superclaude")
    except ImportError as exc:
        return CheckResult(
            id="install.package",
            name="SuperClaude package",
            category=CATEGORY,
            status=CheckStatus.FAIL,
            message=f"Could not import superclaude: {redact_secrets(str(exc))}",
            remediation="Install SuperClaude with 'uv pip install superclaude' or 'uv pip install -e .'.",
        )
    except Exception as exc:
        return CheckResult(
            id="install.package",
            name="SuperClaude package",
            category=CATEGORY,
            status=CheckStatus.FAIL,
            message=(
                f"SuperClaude failed to initialize during import: "
                f"{redact_secrets(str(exc))}"
            ),
            details=[f"Exception type: {type(exc).__name__}"],
            remediation="Inspect the package installation and reinstall SuperClaude with 'uv pip install --force-reinstall superclaude'.",
        )

    pkg_version = getattr(pkg, "__version__", "unknown")
    pkg_file = getattr(pkg, "__file__", None)
    pkg_dir = Path(pkg_file).parent if pkg_file else None
    pkg_path = str(pkg_dir) if pkg_dir else "unknown"

    try:
        dist = importlib.metadata.distribution("superclaude")
    except importlib.metadata.PackageNotFoundError:
        if _is_verified_source_checkout(pkg_dir):
            return CheckResult(
                id="install.package",
                name="SuperClaude package",
                category=CATEGORY,
                status=CheckStatus.WARNING,
                message=(
                    f"SuperClaude {pkg_version} is running from a verified source checkout "
                    "(package metadata not installed)"
                ),
                details=[
                    f"Location: {pkg_path}",
                    "Install mode: verified source checkout",
                ],
                remediation="Run 'uv pip install -e .' to register package metadata and entry points.",
            )
        return CheckResult(
            id="install.package",
            name="SuperClaude package",
            category=CATEGORY,
            status=CheckStatus.WARNING,
            message=(
                f"SuperClaude {pkg_version} is importable as an unregistered package "
                "(outside a verified SuperClaude repository)"
            ),
            details=[
                f"Location: {pkg_path}",
                "Install mode: unregistered importable package",
            ],
            remediation="Install SuperClaude properly with 'uv pip install superclaude' or 'uv pip install -e .'.",
        )
    except Exception as exc:  # pragma: no cover - defensive for corrupt dist-info
        return CheckResult(
            id="install.package",
            name="SuperClaude package",
            category=CATEGORY,
            status=CheckStatus.FAIL,
            message=f"SuperClaude package metadata is unreadable: {exc}",
            details=[f"Location: {pkg_path}"],
            remediation="Reinstall SuperClaude with 'uv pip install --force-reinstall superclaude'.",
        )

    mode = _detect_install_mode(dist)
    return CheckResult(
        id="install.package",
        name="SuperClaude package",
        category=CATEGORY,
        status=CheckStatus.PASS,
        message=f"SuperClaude {dist.version} installed ({mode})",
        details=[
            f"Location: {pkg_path}",
            f"Install mode: {mode}",
        ],
    )


def check_dependencies() -> CheckResult:
    """Verify core runtime dependencies are importable."""
    missing: List[str] = []
    found: List[str] = []

    for dep in REQUIRED_DEPENDENCIES:
        spec = importlib.util.find_spec(dep)
        if spec is None:
            missing.append(dep)
            continue
        try:
            ver = importlib.metadata.version(dep)
            found.append(f"{dep}=={ver}")
        except importlib.metadata.PackageNotFoundError:
            found.append(f"{dep} (importable)")

    if not missing:
        return CheckResult(
            id="install.dependencies",
            name="Required dependencies",
            category=CATEGORY,
            status=CheckStatus.PASS,
            message="All required runtime dependencies are available",
            details=found,
        )

    return CheckResult(
        id="install.dependencies",
        name="Required dependencies",
        category=CATEGORY,
        status=CheckStatus.FAIL,
        message=f"Missing required dependencies: {', '.join(missing)}",
        details=found,
        remediation="Run 'uv pip install -e .' or 'uv sync' to install missing dependencies.",
    )


def _normalize_ep_target(value: object) -> str:
    """Extract the module target from an entry-point value string."""
    if not isinstance(value, str):
        return ""
    return value.split(":", 1)[0].strip()


def _ep_dist_matches_superclaude(ep: object) -> Optional[bool]:
    """
    Check whether an entry point's owning distribution is superclaude.

    Returns True if it matches, False if owned by another distribution,
    or None if distribution metadata is unavailable on the entry point.
    """
    dist = getattr(ep, "dist", None)
    if dist is None:
        return None
    dist_name = getattr(dist, "name", None)
    if not dist_name:
        meta = getattr(dist, "metadata", None)
        if meta is not None and hasattr(meta, "get"):
            dist_name = meta.get("Name")
    if not isinstance(dist_name, str) or not dist_name.strip():
        return None
    return dist_name.strip().lower().replace("_", "-") == "superclaude"


def check_pytest_plugin() -> CheckResult:
    """Verify the exact superclaude pytest11 entry point without loading plugin code."""
    try:
        eps = list(importlib.metadata.entry_points(group="pytest11"))
    except Exception as exc:
        return CheckResult(
            id="install.pytest_plugin",
            name="Pytest plugin registration",
            category=CATEGORY,
            status=CheckStatus.FAIL,
            message=f"Failed to inspect pytest11 entry points: {exc}",
            remediation="Reinstall SuperClaude with 'uv pip install -e .'.",
        )

    named_matches = [
        ep for ep in eps if getattr(ep, "name", None) == EXPECTED_PYTEST_EP_NAME
    ]
    exact_matches = [
        ep
        for ep in named_matches
        if _normalize_ep_target(getattr(ep, "value", "")) == EXPECTED_PYTEST_EP_TARGET
    ]
    owned_matches = [
        ep for ep in exact_matches if _ep_dist_matches_superclaude(ep) is not False
    ]

    if owned_matches:
        ep = owned_matches[0]
        dist_owner = getattr(getattr(ep, "dist", None), "name", None)
        details = [
            f"Entry point: {ep.name} = {ep.value}",
            "Runtime execution: not invoked during read-only diagnostics",
        ]
        if dist_owner:
            details.append(f"Distribution: {dist_owner}")
        return CheckResult(
            id="install.pytest_plugin",
            name="Pytest plugin registration",
            category=CATEGORY,
            status=CheckStatus.PASS,
            message="SuperClaude pytest11 entry point is registered (registration only)",
            details=details,
        )

    if exact_matches:
        foreign = [
            f"{ep.name} = {ep.value} (dist: {getattr(getattr(ep, 'dist', None), 'name', 'unknown')})"
            for ep in exact_matches
        ]
        return CheckResult(
            id="install.pytest_plugin",
            name="Pytest plugin registration",
            category=CATEGORY,
            status=CheckStatus.FAIL,
            message="Pytest11 entry point 'superclaude' is owned by an unrelated distribution",
            details=foreign,
            remediation="Reinstall SuperClaude with 'uv pip install --force-reinstall -e .'.",
        )

    if named_matches:
        bad_targets = [
            f"{ep.name} = {getattr(ep, 'value', '<missing>')}" for ep in named_matches
        ]
        return CheckResult(
            id="install.pytest_plugin",
            name="Pytest plugin registration",
            category=CATEGORY,
            status=CheckStatus.FAIL,
            message=(
                f"Pytest11 entry point '{EXPECTED_PYTEST_EP_NAME}' points to unexpected target"
            ),
            details=bad_targets
            + [f"Expected: {EXPECTED_PYTEST_EP_NAME} = {EXPECTED_PYTEST_EP_TARGET}"],
            remediation="Reinstall SuperClaude with 'uv pip install --force-reinstall -e .'.",
        )

    try:
        importlib.metadata.distribution("superclaude")
        has_dist = True
    except importlib.metadata.PackageNotFoundError:
        has_dist = False
    except Exception:
        has_dist = False

    if not has_dist:
        return CheckResult(
            id="install.pytest_plugin",
            name="Pytest plugin registration",
            category=CATEGORY,
            status=CheckStatus.WARNING,
            message="SuperClaude pytest11 entry point not registered (source checkout)",
            details=["Running from source without package installation"],
            remediation="Run 'uv pip install -e .' to register the pytest plugin.",
        )

    return CheckResult(
        id="install.pytest_plugin",
        name="Pytest plugin registration",
        category=CATEGORY,
        status=CheckStatus.FAIL,
        message="SuperClaude pytest11 entry point not found",
        details=[
            f"Expected entry point: {EXPECTED_PYTEST_EP_NAME} = {EXPECTED_PYTEST_EP_TARGET}"
        ],
        remediation="Reinstall SuperClaude with 'uv pip install --force-reinstall -e .'.",
    )


def run_installation_checks() -> List[CheckResult]:
    """Run all installation diagnostic checks."""
    return [
        check_python_version(),
        check_package_installation(),
        check_dependencies(),
        check_pytest_plugin(),
    ]
