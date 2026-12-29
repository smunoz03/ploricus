"""The PoC verification seam sits in front of every report acceptance."""

from __future__ import annotations

from ploricus.report.verification import VerifiedFinding, verify_finding


def test_stub_accepts_every_finding_unchanged() -> None:
    finding = {"title": "SQLi", "severity": "high", "poc_script_code": "curl x"}
    verified = verify_finding(finding, None)
    assert isinstance(verified, VerifiedFinding)
    assert verified.fields == finding
    assert verified.fields is not finding
