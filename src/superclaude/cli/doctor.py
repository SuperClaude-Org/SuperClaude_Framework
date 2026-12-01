"""
SuperClaude Doctor Command

Health check for SuperClaude installation and integrations.
"""

from __future__ import annotations

from typing import Any, Dict, Optional

from .diagnostics import DiagnosticReport, run_diagnostics


def run_doctor_report(
    verbose: bool = False,
    category: Optional[str] = None,
) -> DiagnosticReport:
    """Run Doctor 2.0 diagnostics and return the structured DiagnosticReport."""
    _ = verbose  # Kept for signature parity; reporter controls verbosity.
    return run_diagnostics(category=category)


def run_doctor(
    verbose: bool = False,
    category: Optional[str] = None,
) -> Dict[str, Any]:
    """
    Run SuperClaude health checks.

    Preserves the backward-compatible return schema:
        {"checks": [{"name": str, "passed": bool, "details": list[str]}, ...], "passed": bool}
    while including additional Doctor 2.0 metadata.
    """
    report = run_doctor_report(verbose=verbose, category=category)
    return report.to_dict()
