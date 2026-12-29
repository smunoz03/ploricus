"""Proof-of-concept verification seam for candidate findings.

Every candidate finding passes through :func:`verify_finding` immediately before it
is accepted into the report (``ReportState.add_vulnerability_report``), at both
acceptance sites in ``ploricus/tools/reporting/tool.py``. Keeping verification behind
this single function lets a refuter-pass / belief-tracking implementation replace the
stub without being tangled into the agent loop.

The verification that already exists elsewhere (CVSS and field validation, HTTP
exchange-id checks against Caido, duplicate detection) still runs *before* this seam;
nothing is removed. The stub accepts exactly what that existing logic accepted.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import TYPE_CHECKING, Any


if TYPE_CHECKING:
    from agents import RunContextWrapper


@dataclass(frozen=True)
class VerifiedFinding:
    """A finding that cleared verification, ready to be persisted.

    ``fields`` are the keyword arguments for ``ReportState.add_vulnerability_report``.
    A verifier may amend them (e.g. downgrade ``confidence``, attach refuter notes in
    ``counterevidence``), which is why acceptance uses this object and not the input.
    """

    fields: dict[str, Any]
    verification: dict[str, Any] = field(default_factory=dict)


def verify_finding(
    finding: dict[str, Any],
    sandbox_context: RunContextWrapper | None,
) -> VerifiedFinding | None:
    """Decide whether a candidate finding is accepted into the report.

    Args:
        finding: Candidate fields, keyed like ``add_vulnerability_report``'s keyword
            arguments (title, severity, poc_script_code, http_exchange_ids, ...).
            Treat as read-only; return amendments in the ``VerifiedFinding``.
        sandbox_context: The calling agent's run context, the same object tools use to
            reach the sandbox and Caido proxy. A real verifier would replay the PoC
            through it. ``None`` when no sandbox is available.

    Returns:
        A :class:`VerifiedFinding` to accept the finding, or ``None`` to reject it.

    TODO(poc-verification): replace this pass-through with the refuter pass and
    belief tracking. Until then every finding is accepted unchanged, which matches
    the behaviour before this seam existed.
    """
    del sandbox_context  # unused until real verification replays the PoC
    return VerifiedFinding(fields=dict(finding), verification={"status": "unverified-stub"})
