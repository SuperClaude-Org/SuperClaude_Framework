"""Data models for SuperClaude Doctor 2.0 diagnostics."""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Any, Dict, List, Optional


class CheckStatus(str, Enum):
    """Outcome status of an individual diagnostic check."""

    PASS = "PASS"
    WARNING = "WARNING"
    FAIL = "FAIL"
    SKIPPED = "SKIPPED"


@dataclass
class CheckResult:
    """Structured result for a single diagnostic check."""

    id: str
    name: str
    category: str
    status: CheckStatus
    message: str
    details: List[str] = field(default_factory=list)
    remediation: Optional[str] = None
    optional: bool = False

    @property
    def passed(self) -> bool:
        """Return True unless this is a non-optional failure."""
        if self.status == CheckStatus.FAIL:
            return self.optional
        return True

    def to_dict(self) -> Dict[str, Any]:
        """Serialize check result to a JSON-compatible dictionary."""
        return {
            "id": self.id,
            "name": self.name,
            "category": self.category,
            "status": self.status.value,
            "passed": self.passed,
            "message": self.message,
            "details": list(self.details),
            "remediation": self.remediation,
            "optional": self.optional,
        }


@dataclass
class DiagnosticReport:
    """Aggregated report across all executed diagnostic checks."""

    checks: List[CheckResult]
    version: str

    @property
    def overall_passed(self) -> bool:
        """Return True when no required check has failed."""
        return not any(
            check.status == CheckStatus.FAIL and not check.optional
            for check in self.checks
        )

    @property
    def overall_status(self) -> CheckStatus:
        """Compute aggregate status across all checks."""
        if not self.overall_passed:
            return CheckStatus.FAIL
        if any(
            check.status in (CheckStatus.WARNING, CheckStatus.FAIL)
            for check in self.checks
        ):
            return CheckStatus.WARNING
        return CheckStatus.PASS

    @property
    def summary(self) -> Dict[str, int]:
        """Return counts grouped by status."""
        counts = {
            "total": len(self.checks),
            "passed": 0,
            "warning": 0,
            "failed": 0,
            "skipped": 0,
        }
        for check in self.checks:
            if check.status == CheckStatus.PASS:
                counts["passed"] += 1
            elif check.status == CheckStatus.WARNING:
                counts["warning"] += 1
            elif check.status == CheckStatus.FAIL:
                counts["failed"] += 1
            elif check.status == CheckStatus.SKIPPED:
                counts["skipped"] += 1
        return counts

    def to_dict(self) -> Dict[str, Any]:
        """Serialize full report to a JSON-compatible dictionary."""
        return {
            "version": self.version,
            "status": self.overall_status.value,
            "passed": self.overall_passed,
            "summary": self.summary,
            "checks": [check.to_dict() for check in self.checks],
        }
