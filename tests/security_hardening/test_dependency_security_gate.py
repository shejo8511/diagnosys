"""Negative controls for the exact stable policy, never vulnerability ignores."""
from copy import deepcopy
import hashlib
import importlib.util
import json
from pathlib import Path
import subprocess
from types import SimpleNamespace
import xml.etree.ElementTree as ET

import pytest


ROOT = Path(__file__).resolve().parents[2]
SPEC = importlib.util.spec_from_file_location("dependency_security_gate", ROOT / "scripts/dependency_security_gate.py")
gate = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(gate)
EMPTY_EXCEPTIONS = {"schema_version": 1, "exceptions": []}
INSTALLED = {"twisted": gate.VERSION, "pip": "26.2"}
LOCK = {"twisted": gate.VERSION}


def policy():
    return deepcopy(gate.EXPECTED)


def audit():
    return {"dependencies": [
        {"name": "Twisted", "version": gate.VERSION, "vulns": []},
        {"name": "pip", "version": "26.2", "vulns": []},
    ], "fixes": []}


def classify(report, installed=None):
    return gate.classify_audit(report, INSTALLED if installed is None else installed, LOCK)


@pytest.mark.parametrize("value", [policy(), json.loads((ROOT / "security/twisted_stable_policy.json").read_text())])
def test_exact_stable_policy_is_accepted(value):
    gate.validate_policy(value, EMPTY_EXCEPTIONS)


@pytest.mark.parametrize("field", ["review_date", "hard_review_deadline", "review_checkpoint",
                                   "stable_replacement_grace_days", "production_allowed"])
def test_rc_time_and_prerelease_controls_are_retired(field):
    assert field not in policy()
    gate.validate_policy(policy(), EMPTY_EXCEPTIONS)


@pytest.mark.parametrize("key,value", [
    ("allowed_version", "26.4.0"), ("allowed_version", "26.10.0rc2"),
    ("allowed_version", ">=26.10.0rc1"), ("package", "*"),
    ("review_date", "2026-11-18"), ("hard_review_deadline", "2027-11-18"),
    ("production_allowed", True), ("production_allowed", 0),
    ("schema_version", True), ("stable_replacement_grace_days", False),
    ("stable_replacement_grace_days", 1), ("wheel_sha256", "0" * 64),
    ("allowed_scopes", ["PRODUCTION"]), ("owner_decision", "AUTOMATIC_EXTENSION"),
])
def test_policy_cannot_broaden_scope(key, value):
    changed = policy()
    changed[key] = value
    with pytest.raises(ValueError):
        gate.validate_policy(changed, EMPTY_EXCEPTIONS)


@pytest.mark.parametrize("exceptions", [
    {"schema_version": True, "exceptions": []},
    {"schema_version": 1, "exceptions": [{"advisory": "GHSA-8pqf-f4m5-798g"}]},
    {"schema_version": 1, "exceptions": [], "ignore": "*"},
])
def test_no_advisory_exception_can_be_reintroduced(exceptions):
    with pytest.raises(ValueError):
        gate.validate_policy(policy(), exceptions)


def test_duplicate_json_fields_fail_closed():
    with pytest.raises(ValueError):
        gate.parse_json('{"exceptions": [], "exceptions": []}')


def test_empty_complete_audit_is_the_only_accepted_result():
    assert classify(audit()) == {
        "raw": 0, "canonical": 0, "duplicates": 0, "approved": 0,
        "unapproved": 0, "metadata_reconciliation": False,
    }


@pytest.mark.parametrize("primary,aliases", [
    ("CVE-2026-106454", ["GHSA-8pqf-f4m5-798g"]),
    ("GHSA-8pqf-f4m5-798g", ["CVE-2026-106454"]),
    ("GHSA-q7qq-6mhp-9rc4", ["CVE-2026-115877"]),
])
def test_fixed_stable_findings_require_metadata_reconciliation_not_exception(primary, aliases):
    report = audit()
    report["dependencies"][0]["vulns"] = [{"id": primary, "aliases": aliases}]
    counts = classify(report)
    assert counts["approved"] == 0 and counts["unapproved"] == 1
    assert counts["metadata_reconciliation"] is True


@pytest.mark.parametrize("aliases", [[], ["CVE-OTHER"], ["CVE-OTHER", "PYSEC-OTHER"]])
def test_unknown_advisories_are_never_approved(aliases):
    report = audit()
    report["dependencies"][0]["vulns"] = [{"id": "GHSA-unapproved", "aliases": aliases}]
    assert classify(report)["unapproved"] == 1 and classify(report)["approved"] == 0


def test_alias_duplicates_are_counted_but_not_ignored():
    report = audit()
    report["dependencies"][0]["vulns"] = [
        {"id": "GHSA-example", "aliases": ["CVE-EXAMPLE"]},
        {"id": "CVE-EXAMPLE", "aliases": ["GHSA-example"]},
    ]
    counts = classify(report)
    assert counts["raw"] == 2 and counts["canonical"] == 1 and counts["duplicates"] == 1
    assert counts["unapproved"] == 1 and counts["approved"] == 0


def test_other_package_finding_is_not_approved():
    report = audit()
    report["dependencies"][1]["vulns"] = [{"id": "CVE-OTHER", "aliases": []}]
    assert classify(report)["unapproved"] == 1


@pytest.mark.parametrize("version", ["26.4.0", "26.10.0rc1", "26.10.0rc2", "26.10.1"])
def test_installed_version_drift_fails(version):
    with pytest.raises(ValueError):
        classify(audit(), dict(INSTALLED, twisted=version))


@pytest.mark.parametrize("kind", ["empty", "skip", "duplicate", "missing", "extra", "version", "findings", "fix"])
def test_incomplete_or_mutating_audit_fails(kind):
    report = audit()
    if kind == "empty":
        report["dependencies"] = []
    elif kind == "skip":
        report["dependencies"][0]["skip_reason"] = "unavailable"
    elif kind == "duplicate":
        report["dependencies"] *= 2
    elif kind == "missing":
        report["dependencies"].pop()
    elif kind == "extra":
        report["dependencies"].append({"name": "unexpected", "version": "1.0", "vulns": []})
    elif kind == "version":
        report["dependencies"][0]["version"] = "26.4.0"
    elif kind == "findings":
        del report["dependencies"][0]["vulns"]
    elif kind == "fix":
        report["fixes"] = [{"name": "Twisted"}]
    with pytest.raises(ValueError):
        classify(report)


@pytest.fixture
def upstream():
    advisories = {}
    for key, cve in gate.ADVISORIES.items():
        advisories[key] = {
            "ghsa_id": key, "cve_id": cve, "withdrawn_at": None,
            "identifiers": [{"value": key}, {"value": cve}],
            "vulnerabilities": [{"package": {"ecosystem": "pip", "name": "Twisted"},
                                 "vulnerable_version_range": "<= 26.4.0",
                                 "first_patched_version": None if key == "GHSA-8pqf-f4m5-798g" else "26.10.0rc1"}],
        }
    return advisories, {"info": {"name": "Twisted"}, "releases": {gate.VERSION: [{"yanked": False}]}}


def test_reviewed_upstream_facts_and_approved_stable_release(upstream):
    advisories, releases = upstream
    releases["releases"]["26.10.0rc2"] = [{"yanked": False}]
    gate.validate_upstream(advisories, releases)


@pytest.mark.parametrize("version", ["26.10.1", "27.0.0", "27.1.0"])
def test_newer_stable_release_does_not_reactivate_rc_availability_blocker(upstream, version):
    advisories, releases = upstream
    releases["releases"][version] = [{"yanked": False}]
    gate.validate_upstream(advisories, releases)


@pytest.mark.parametrize("files", [None, [], [{"yanked": True}], [{}]])
def test_approved_stable_release_must_be_present_and_not_yanked(upstream, files):
    advisories, releases = upstream
    releases["releases"][gate.VERSION] = files
    with pytest.raises(ValueError):
        gate.validate_upstream(advisories, releases)


@pytest.mark.parametrize("kind", ["missing", "identity", "alias", "range", "fix", "scope", "withdrawn"])
def test_upstream_material_change_requires_review(upstream, kind):
    advisories, releases = upstream
    key = next(iter(gate.ADVISORIES))
    entry = advisories[key]
    if kind == "missing":
        del advisories[key]
    elif kind == "identity":
        entry["cve_id"] = "CVE-OTHER"
    elif kind == "alias":
        entry["identifiers"].append({"value": "CVE-OTHER"})
    elif kind == "range":
        entry["vulnerabilities"][0]["vulnerable_version_range"] = "<= 26.10.0rc1"
    elif kind == "fix":
        entry["vulnerabilities"][0]["first_patched_version"] = "26.10.0rc2"
    elif kind == "scope":
        entry["vulnerabilities"][0]["package"]["name"] = "another"
    else:
        entry["withdrawn_at"] = "2026-10-25"
    with pytest.raises(ValueError):
        gate.validate_upstream(advisories, releases)


@pytest.fixture
def artifact():
    return {"info": {"name": "Twisted", "version": gate.VERSION}, "vulnerabilities": [], "urls": [{
        "filename": gate.WHEEL_NAME, "packagetype": "bdist_wheel",
        "yanked": False, "digests": {"sha256": gate.WHEEL_SHA256},
        "url": "https://files.pythonhosted.org/synthetic-test-wheel.whl",
        "requires_python": ">=3.10",
    }]}


def test_exact_official_artifact_is_required(artifact):
    gate.validate_artifact(artifact)


@pytest.mark.parametrize("kind", ["hash", "host", "http", "yanked", "missing", "version", "advisory", "python"])
def test_changed_artifact_fails_closed(artifact, kind):
    wheel = artifact["urls"][0]
    if kind == "hash":
        wheel["digests"]["sha256"] = "0" * 64
    elif kind == "host":
        wheel["url"] = "https://example.invalid/wheel.whl"
    elif kind == "http":
        wheel["url"] = "http://files.pythonhosted.org/wheel.whl"
    elif kind == "yanked":
        wheel["yanked"] = True
    elif kind == "missing":
        artifact["urls"] = []
    elif kind == "version":
        artifact["info"]["version"] = "26.10.0rc2"
    elif kind == "advisory":
        artifact["vulnerabilities"] = [{"id": "unapproved"}]
    else:
        wheel["requires_python"] = ">=3.14"
    with pytest.raises(ValueError):
        gate.validate_artifact(artifact)


def runtime_cases():
    names = ["test_exact_twisted_security_fix[" + label + "]" for label in gate.FIX_LABELS]
    names += ["test_daphne_rejects_invalid_header_without_dispatch[" + label + "]"
              for label in ("bare_lf", "bare_cr", "nul")]
    names += ["test_daphne_real_websocket_activity_never_loads_imap"]
    names += ["synthetic_reachability_guard_" + str(index) for index in range(16)]
    return [ET.Element("testcase", name=name) for name in names]


def test_all_six_fixes_and_real_runtime_proofs_required():
    gate.validate_runtime_report(runtime_cases())


@pytest.mark.parametrize("missing", range(26))
def test_each_missing_fix_or_runtime_proof_fails(missing):
    cases = runtime_cases()
    cases.pop(missing)
    with pytest.raises(ValueError):
        gate.validate_runtime_report(cases)


@pytest.mark.parametrize("outcome", ["skipped", "failure", "error"])
def test_skipped_or_failed_runtime_proof_is_not_pass(outcome):
    cases = runtime_cases()
    ET.SubElement(cases[0], outcome)
    with pytest.raises(ValueError):
        gate.validate_runtime_report(cases)


def test_downloaded_artifact_digest_is_enforced():
    with pytest.raises(ValueError, match="DOWNLOADED_ARTIFACT_DIGEST"):
        gate.validate_installed_wheel(b"not-the-approved-wheel", None)


def test_stable_policy_file_replaces_rc_file():
    assert not (ROOT / "security/twisted_rc_policy.json").exists()
    assert gate.Version(gate.VERSION).is_prerelease is False


def test_duplicate_runtime_cases_do_not_fill_missing_proof():
    cases = runtime_cases()
    cases[-1] = cases[-2]
    with pytest.raises(ValueError):
        gate.validate_runtime_report(cases)


@pytest.mark.parametrize("key,value", [
    ("review_checkpoint", {"status": "PENDING"}),
    ("release_kind", "RC"), ("allowed_version", "26.10.0rc1"),
    ("publishing_repository", "untrusted/twisted"),
])
def test_stable_policy_rejects_prerelease_fallback_or_wrong_publisher(key, value):
    value_policy = policy()
    value_policy[key] = value
    with pytest.raises(ValueError):
        gate.validate_policy(value_policy, EMPTY_EXCEPTIONS)


def test_locked_prerelease_cannot_be_used_as_fallback(tmp_path, monkeypatch):
    (tmp_path / "requirements").mkdir()
    (tmp_path / "requirements/phase5.lock.txt").write_text("Twisted==26.10.0rc1\n")
    monkeypatch.setattr(gate, "ROOT", tmp_path)
    with pytest.raises(ValueError, match="UNAPPROVED_PRERELEASE"):
        gate.locked_versions()


@pytest.mark.parametrize("error", [FileNotFoundError(), OSError(), subprocess.TimeoutExpired("auditor", 1)])
def test_auditor_not_executed_or_timeout_is_unknown(monkeypatch, error):
    def fail(*args, **kwargs):
        raise error
    monkeypatch.setattr(gate.subprocess, "run", fail)
    with pytest.raises(ValueError, match="UNKNOWN"):
        gate.execute_audit("unused-test-auditor")


@pytest.mark.parametrize("result", [
    None, SimpleNamespace(returncode=2, stdout="{}"), SimpleNamespace(returncode=-15, stdout="{}"),
    SimpleNamespace(returncode=0, stdout=""), SimpleNamespace(returncode=0, stdout="not-json"),
    SimpleNamespace(returncode=0, stdout='{"dependencies": []}'),
])
def test_missing_auditor_or_invalid_report_never_becomes_zero_advisories(result):
    with pytest.raises(ValueError):
        gate.evaluate_audit_result(result, INSTALLED, LOCK)


def test_unmapped_advisory_blocks_success():
    report = audit()
    report["dependencies"][0]["vulns"] = [{"id": "UNMAPPED-NEW-ADVISORY", "aliases": []}]
    with pytest.raises(ValueError, match="UNAPPROVED_OR_UNMAPPED"):
        gate.evaluate_audit_result(SimpleNamespace(returncode=1, stdout=json.dumps(report)), INSTALLED, LOCK)


def test_audit_exit_zero_cannot_hide_findings():
    report = audit()
    report["dependencies"][0]["vulns"] = [{"id": "GHSA-unapproved", "aliases": []}]
    with pytest.raises(ValueError, match="EXIT_STATUS_MISMATCH"):
        gate.evaluate_audit_result(SimpleNamespace(returncode=0, stdout=json.dumps(report)), INSTALLED, LOCK)


def test_network_failure_is_unknown(monkeypatch):
    def fail(*args, **kwargs):
        raise OSError("synthetic offline test")
    monkeypatch.setattr(gate.urllib.request, "urlopen", fail)
    with pytest.raises(ValueError, match="NETWORK_UNKNOWN"):
        gate.fetch_json("https://pypi.org/pypi/Twisted/json")


@pytest.fixture
def provenance():
    # Synthetic unit metadata; no unit test claims a real signature was valid.
    return {"attestation_bundles": [{"publisher": {"kind": "GitHub", "repository": "twisted/twisted",
            "workflow": "test.yaml", "environment": "release"}, "attestations": [{"synthetic": True}]}]}


@pytest.mark.parametrize("field,value", [
    ("kind", "untrusted"), ("repository", "other/twisted"),
    ("workflow", "other.yaml"), ("environment", "preview"),
])
def test_incorrect_provenance_publisher_blocks(provenance, field, value):
    provenance["attestation_bundles"][0]["publisher"][field] = value
    with pytest.raises(ValueError, match="PROVENANCE"):
        gate.validate_provenance(provenance)


@pytest.mark.parametrize("provenance", [{}, {"attestation_bundles": []}, {"attestation_bundles": None}])
def test_unavailable_provenance_is_not_success(provenance):
    with pytest.raises(ValueError, match="PROVENANCE"):
        gate.validate_provenance(provenance)


def test_absent_attestation_signature_blocks(provenance):
    provenance["attestation_bundles"][0]["attestations"] = []
    with pytest.raises(ValueError, match="ATTESTATION_MISSING"):
        gate.validate_provenance(provenance)


@pytest.mark.parametrize("returncode", [1, 2, -15])
def test_cryptographic_verification_failure_cannot_pass(monkeypatch, provenance, returncode):
    monkeypatch.setattr(gate.subprocess, "run", lambda *a, **kw: SimpleNamespace(returncode=returncode))
    with pytest.raises(ValueError, match="CRYPTOGRAPHIC_VERIFICATION_FAILED"):
        gate.verify_provenance("synthetic-verifier", provenance, b"synthetic artifact")


def test_missing_provenance_verifier_is_unknown(monkeypatch, provenance):
    def fail(*args, **kwargs):
        raise FileNotFoundError()
    monkeypatch.setattr(gate.subprocess, "run", fail)
    with pytest.raises(ValueError, match="PROVENANCE_VERIFICATION_UNKNOWN"):
        gate.verify_provenance("synthetic-verifier", provenance, b"synthetic artifact")


def test_exit_zero_without_provenance_receipt_cannot_pass(monkeypatch, provenance):
    monkeypatch.setattr(gate.subprocess, "run", lambda *a, **kw:
                        SimpleNamespace(returncode=0, stdout="", stderr=""))
    with pytest.raises(ValueError, match="SUCCESS_RECEIPT_MISSING"):
        gate.verify_provenance("synthetic-verifier", provenance, b"synthetic artifact")


def test_twisted_probe_process_failure_blocks_gate(monkeypatch):
    for name, value in {"DJANGO_SETTINGS_MODULE": "exam_core.settings_test",
                        "TEST_DB_NAME": "test_diagnosys_phase2", "TEST_DB_HOST": "localhost",
                        "TEST_DB_PORT": "5434"}.items():
        monkeypatch.setenv(name, value)
    def fail(*args, **kwargs):
        raise subprocess.CalledProcessError(1, "synthetic-probe")
    monkeypatch.setattr(gate.subprocess, "run", fail)
    with pytest.raises(subprocess.CalledProcessError):
        gate.runtime_proof()


@pytest.fixture
def carried_proof(tmp_path, monkeypatch, provenance):
    # Synthetic trusted-anchor fixture: this unit test does not verify a signature.
    wheel = b"synthetic-approved-artifact"
    digest = hashlib.sha256(wheel).hexdigest()
    provenance_raw = json.dumps(provenance).encode()
    proof = {"status": "PASS", "cryptographic_verification": True,
             "wheel_sha256": digest, "provenance_sha256": hashlib.sha256(provenance_raw).hexdigest()}
    receipt = {"status": "PASS", "gate": 4, "artifact_verified": True, "provenance_verified": True,
               "tls_certificate_verification": True, "hostname_verification": True}
    for name, raw in {"gate4-retry-result.json": json.dumps(receipt).encode(),
                      "06_provenance_receipt.json": json.dumps(proof).encode(),
                      "official-provenance.json": provenance_raw, gate.WHEEL_NAME: wheel}.items():
        (tmp_path / name).write_bytes(raw)
    monkeypatch.setattr(gate, "GATE4_RECEIPT_SHA256", hashlib.sha256((tmp_path / "gate4-retry-result.json").read_bytes()).hexdigest())
    monkeypatch.setattr(gate, "GATE4_PROVENANCE_RECEIPT_SHA256", hashlib.sha256((tmp_path / "06_provenance_receipt.json").read_bytes()).hexdigest())
    monkeypatch.setattr(gate, "WHEEL_SHA256", digest)
    return tmp_path, wheel


def test_exact_approved_proof_can_be_carried_without_network_or_reverification(carried_proof, monkeypatch):
    directory, wheel = carried_proof
    def forbidden(*args, **kwargs):
        pytest.fail("CARRIED_PROOF_MUST_NOT_DOWNLOAD_OR_REVERIFY")
    monkeypatch.setattr(gate, "fetch_bytes", forbidden)
    monkeypatch.setattr(gate, "verify_provenance", forbidden)
    assert gate.carried_artifact(directory) == wheel


@pytest.mark.parametrize("name", ["gate4-retry-result.json", "06_provenance_receipt.json",
                                   "official-provenance.json", gate.WHEEL_NAME])
def test_any_tampered_carried_evidence_fails(carried_proof, name):
    directory, _ = carried_proof
    path = directory / name
    path.write_bytes(path.read_bytes() + b"changed")
    with pytest.raises(ValueError):
        gate.carried_artifact(directory)


@pytest.mark.parametrize("name", ["gate4-retry-result.json", "06_provenance_receipt.json",
                                   "official-provenance.json", gate.WHEEL_NAME])
def test_missing_carried_evidence_fails_closed(carried_proof, name):
    directory, _ = carried_proof
    (directory / name).unlink()
    with pytest.raises(OSError):
        gate.carried_artifact(directory)


@pytest.mark.parametrize("field", ["artifact_verified", "provenance_verified", "hostname_verification",
                                   "tls_certificate_verification"])
def test_carried_proof_requires_all_success_conditions(carried_proof, monkeypatch, field):
    directory, _ = carried_proof
    path = directory / "gate4-retry-result.json"
    receipt = json.loads(path.read_bytes())
    receipt[field] = False
    raw = json.dumps(receipt).encode()
    path.write_bytes(raw)
    monkeypatch.setattr(gate, "GATE4_RECEIPT_SHA256", hashlib.sha256(raw).hexdigest())
    with pytest.raises(ValueError, match="GATE4_PROOF_NOT_COMPLETE"):
        gate.carried_artifact(directory)
