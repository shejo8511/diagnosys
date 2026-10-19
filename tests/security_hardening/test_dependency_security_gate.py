"""Negative controls for the exact exception; no live audit is mocked here."""

from copy import deepcopy
from datetime import date
import hashlib
import importlib.util
from pathlib import Path

import pytest


ROOT = Path(__file__).resolve().parents[2]
SPEC = importlib.util.spec_from_file_location("dependency_security_gate", ROOT / "scripts/dependency_security_gate.py")
gate = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(gate)


def policy():
    return {"schema_version": 1, "exceptions": [deepcopy(gate.EXPECTED)]}


def audit():
    return {"dependencies": [{"name": "Twisted", "version": "26.4.0", "vulns": [
        {"id": gate.CVE, "aliases": [gate.ADVISORY], "fix_versions": []}
    ]}], "fixes": []}


@pytest.mark.parametrize("day", [date(2026, 10, 18), date(2026, 11, 17)])
def test_policy_active_window(day):
    gate.validate_policy(policy(), day)


@pytest.mark.parametrize("day", [date(2026, 10, 17), date(2026, 11, 18), date(2027, 1, 1)])
def test_policy_fails_before_approval_and_at_expiration(day):
    with pytest.raises(ValueError):
        gate.validate_policy(policy(), day)


@pytest.mark.parametrize("key,value", [
    ("allowed_version", "26.4.1"), ("advisory", "GHSA-unapproved"),
    ("expires_on", "2027-11-18"), ("production_allowed", True),
    ("production_allowed", 0), ("git_publication_allowed", 1),
    ("aliases", [gate.CVE, "PYSEC-UNREVIEWED"]), ("package", "*"),
    ("reachability_test", "tests/characterization/test_pdf.py"),
])
def test_policy_cannot_broaden_scope(key, value):
    changed = policy()
    changed["exceptions"][0][key] = value
    with pytest.raises(ValueError):
        gate.validate_policy(changed, date(2026, 10, 18))


def test_duplicate_json_fields_fail_closed():
    with pytest.raises(ValueError):
        gate.parse_json('{"exceptions": [], "exceptions": []}')


@pytest.mark.parametrize("primary,alias", [(gate.CVE, gate.ADVISORY), (gate.ADVISORY, gate.CVE)])
def test_only_exact_alias_pair_is_approved(primary, alias):
    report = audit()
    report["dependencies"][0]["vulns"][0].update(id=primary, aliases=[alias])
    assert gate.classify_audit(report, "26.4.0") == {"raw": 1, "approved": 1, "unapproved": 0}


@pytest.mark.parametrize("field,value", [
    ("id", "CVE-OTHER"), ("aliases", []), ("aliases", [gate.ADVISORY, "CVE-OTHER"]),
    ("fix_versions", ["26.5.0"]),
])
def test_unreviewed_or_fixed_finding_is_not_allowed(field, value):
    report = audit()
    report["dependencies"][0]["vulns"][0][field] = value
    assert gate.classify_audit(report, "26.4.0")["unapproved"] == 1


def test_other_package_or_twisted_advisory_is_not_allowed():
    report = audit()
    report["dependencies"].append({"name": "another-package", "version": "1.0", "vulns": [
        {"id": gate.CVE, "aliases": [gate.ADVISORY], "fix_versions": []}
    ]})
    report["dependencies"][0]["vulns"].append({"id": "CVE-OTHER", "aliases": [], "fix_versions": []})
    assert gate.classify_audit(report, "26.4.0") == {"raw": 3, "approved": 1, "unapproved": 2}


@pytest.mark.parametrize("version", ["26.4.1", "25.5.0"])
def test_installed_version_drift_fails(version):
    with pytest.raises(ValueError):
        gate.classify_audit(audit(), version)


def test_skipped_empty_and_duplicate_audit_packages_fail():
    reports = [{"dependencies": []}, {"dependencies": [{"name": "Twisted", "skip_reason": "unavailable"}]}]
    duplicate = audit()
    duplicate["dependencies"] *= 2
    reports.append(duplicate)
    for report in reports:
        with pytest.raises(ValueError):
            gate.classify_audit(report, "26.4.0")


@pytest.fixture
def upstream(monkeypatch):
    # Only this isolated unit-test metadata uses a synthetic description.
    # The real gate always fetches the official advisory and exact reviewed hash.
    description = "synthetic advisory metadata for negative-control unit tests"
    monkeypatch.setitem(gate.UPSTREAM, "description_sha256", hashlib.sha256(description.encode()).hexdigest())
    advisory = {"ghsa_id": gate.ADVISORY, "cve_id": gate.CVE, "withdrawn_at": None,
                "severity": "medium", "cvss": {"score": 4.3, "vector_string": gate.UPSTREAM["cvss_vector"]},
                "description": description, "identifiers": [{"value": gate.ADVISORY}, {"value": gate.CVE}],
                "vulnerabilities": [{"package": {"ecosystem": "pip", "name": "Twisted"},
                                     "vulnerable_version_range": "<= 26.4.0",
                                     "first_patched_version": None, "vulnerable_functions": []}]}
    releases = {"info": {"name": "Twisted"}, "releases": {"26.4.0": [{"yanked": False}]}}
    return advisory, releases


def test_reviewed_upstream_and_prerelease_do_not_claim_stable_fix(upstream):
    advisory, releases = upstream
    releases["releases"]["26.5.0rc1"] = [{"yanked": False}]
    gate.validate_upstream(advisory, releases)


def test_new_stable_release_invalidates_exception(upstream):
    advisory, releases = upstream
    releases["releases"]["26.5.0"] = [{"yanked": False}]
    with pytest.raises(ValueError):
        gate.validate_upstream(advisory, releases)


@pytest.mark.parametrize("field,value", [
    ("severity", "high"), ("description", "changed impact"),
    ("withdrawn_at", "2026-10-19"), ("cvss", {"score": 7.5}),
])
def test_upstream_material_change_invalidates_exception(upstream, field, value):
    advisory, releases = upstream
    advisory[field] = value
    with pytest.raises(ValueError):
        gate.validate_upstream(advisory, releases)


@pytest.mark.parametrize("field,value", [
    ("vulnerable_version_range", "<= 26.5.0"), ("first_patched_version", "26.5.0"),
])
def test_changed_range_or_published_patch_requires_review(upstream, field, value):
    advisory, releases = upstream
    advisory["vulnerabilities"][0][field] = value
    with pytest.raises(ValueError):
        gate.validate_upstream(advisory, releases)
