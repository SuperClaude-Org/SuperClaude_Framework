"""Terminal and JSON reporting for SuperClaude Doctor 2.0."""

from __future__ import annotations

import io
import json

from .models import CheckStatus, DiagnosticReport

_STATUS_SYMBOLS = {
    CheckStatus.PASS: "✅",
    CheckStatus.WARNING: "⚠️",
    CheckStatus.FAIL: "❌",
    CheckStatus.SKIPPED: "⏭️",
}


def render_json(report: DiagnosticReport) -> str:
    """Serialize a DiagnosticReport as clean, machine-readable JSON."""
    return json.dumps(report.to_dict(), indent=2)


def render_terminal(report: DiagnosticReport, verbose: bool = False) -> str:
    """Render a DiagnosticReport for terminal display."""
    lines = ["🔍 SuperClaude Doctor\n"]

    for check in report.checks:
        symbol = _STATUS_SYMBOLS.get(check.status, "•")
        opt_tag = " [optional]" if check.optional else ""
        lines.append(
            f"{symbol} [{check.category}] {check.name}{opt_tag}: {check.message}"
        )

        if verbose:
            for detail in check.details:
                lines.append(f"    {detail}")
            if check.remediation and check.status in (
                CheckStatus.WARNING,
                CheckStatus.FAIL,
            ):
                lines.append(f"    💡 Fix: {check.remediation}")

    summary = report.summary
    lines.append("")
    lines.append(
        f"Summary: {summary['passed']} passed, {summary['warning']} warning(s), "
        f"{summary['failed']} failed, {summary['skipped']} skipped "
        f"(total {summary['total']})"
    )

    if report.overall_passed:
        lines.append("✅ SuperClaude is healthy")
    else:
        required_failures = sum(
            1 for c in report.checks if c.status == CheckStatus.FAIL and not c.optional
        )
        lines.append(
            f"⚠️  {required_failures}/{summary['total']} required check(s) failed"
        )

    output = "\n".join(lines)

    # Optionally enhance with Rich table summary when Rich is installed in TTY-safe mode
    try:
        from rich.console import Console  # noqa: F401
    except ImportError:
        return output

    buf = io.StringIO()
    console = Console(file=buf, force_terminal=False, no_color=True, width=120)
    console.print(output, highlight=False, markup=False)
    return buf.getvalue().rstrip("\n")
