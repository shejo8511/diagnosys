"""Fail-closed audit and exact official stable Twisted validation.

The artifact digest binds the owner-verified official PyPI wheel/provenance.
There are no advisory exceptions or prerelease fallbacks. Stable provenance
does not approve the application for production or waive fresh security probes.
"""
import argparse
import hashlib
import importlib.metadata
from io import BytesIO
import json
import os
from pathlib import Path
import subprocess
import sys
import sysconfig
import tempfile
import urllib.request
from urllib.parse import urlsplit
import xml.etree.ElementTree as ET
import zipfile

from packaging.specifiers import SpecifierSet
from packaging.utils import canonicalize_name
from packaging.version import Version


ROOT = Path(__file__).resolve().parents[1]
VERSION = "26.10.0"
WHEEL_NAME = "twisted-26.10.0-py3-none-any.whl"
WHEEL_SHA256 = "3732f42af218925a0fe78d6668db55853f7fb532245a89a2669babe7d3000fa8"
# Owner-accepted Gate 4 evidence, not a generic 'skip verification' switch.
# Only these exact receipts can carry the already verified signature forward.
GATE4_RECEIPT_SHA256 = "3d79da318e4359c9ef664c2a0116e097f5b4588082f99ff20f5290c87269315f"
GATE4_PROVENANCE_RECEIPT_SHA256 = "c7e3b750a9cf53257408454bf805e07b38ee3c6a169274513fcaa89312dea0a1"
ADVISORIES = {
    "GHSA-q7qq-6mhp-9rc4": "CVE-2026-115877",
    "GHSA-cwm5-jh59-mwxr": "CVE-2026-115778",
    "GHSA-2qrf-pqgx-qh9v": "CVE-2026-115774",
    "GHSA-3476-c5c2-fr73": "CVE-2026-115775",
    "GHSA-53xc-49m8-p798": "CVE-2026-115776",
    "GHSA-8pqf-f4m5-798g": "CVE-2026-106454",
}
EXPECTED = {
    "schema_version": 2, "package": "Twisted", "allowed_version": VERSION,
    "wheel_sha256": WHEEL_SHA256, "release_kind": "STABLE",
    "publishing_repository": "twisted/twisted", "approved_on": "2026-11-07",
    "owner_decision": "EXACT_OFFICIAL_TWISTED_STABLE_TRANSITION",
}
FIX_LABELS = ("http", "telnet", "imap_search", "xml", "irc", "imap_redos")
FIX_TEST = "tests/security_hardening/test_twisted_security_fixes.py"
REACHABILITY_TEST = "tests/security_hardening/test_twisted_imap_reachability.py"
HTTP_TEST = "tests/security_hardening/test_daphne_request_smuggling.py"


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, "DUPLICATE_JSON_FIELD")
        result[key] = value
    return result


def parse_json(raw):
    try:
        return json.loads(raw, object_pairs_hook=unique_object)
    except json.JSONDecodeError:
        raise ValueError("INVALID_JSON_UNKNOWN_RESULT") from None


def validate_policy(policy, exceptions):
    require(isinstance(policy, dict), "POLICY_SCHEMA")
    # JSON identity also distinguishes bool from int and rejects extra fields.
    require(json.dumps(policy, sort_keys=True) == json.dumps(EXPECTED, sort_keys=True),
            "POLICY_NOT_EXACT_OWNER_DECISION")
    require(json.dumps(exceptions, sort_keys=True) ==
            json.dumps({"schema_version": 1, "exceptions": []}, sort_keys=True),
            "ADVISORY_EXCEPTIONS_FORBIDDEN")
    require(not Version(VERSION).is_prerelease and not Version(VERSION).is_devrelease,
            "STABLE_VERSION_REQUIRED")


def validate_upstream(advisories, package):
    require(set(advisories) == set(ADVISORIES), "UPSTREAM_MISSING_ADVISORY")
    for key, expected_cve in ADVISORIES.items():
        advisory = advisories[key]
        require(advisory["ghsa_id"] == key and advisory["cve_id"] == expected_cve,
                "UPSTREAM_IDENTITY")
        require(advisory.get("withdrawn_at") is None, "UPSTREAM_WITHDRAWN_REVIEW_REQUIRED")
        require({v["value"] for v in advisory["identifiers"]} == {key, expected_cve},
                "UPSTREAM_ALIASES_CHANGED")
        rows = advisory["vulnerabilities"]
        require(len(rows) == 1 and rows[0]["package"] == {"ecosystem": "pip", "name": "Twisted"},
                "UPSTREAM_PACKAGE_SCOPE")
        row = rows[0]
        require(row["vulnerable_version_range"] == "<= 26.4.0", "UPSTREAM_RANGE_CHANGED")
        require(not SpecifierSet(row["vulnerable_version_range"]).contains(VERSION, prereleases=True),
                "STABLE_VERSION_INSIDE_AFFECTED_RANGE")
        # These are the reviewed upstream facts, not permission to install an RC.
        expected_patch = None if key == "GHSA-8pqf-f4m5-798g" else "26.10.0rc1"
        require(row["first_patched_version"] == expected_patch, "UPSTREAM_FIX_METADATA_CHANGED")
    require(canonicalize_name(package["info"]["name"]) == "twisted", "RELEASE_PACKAGE_MISMATCH")
    files = package["releases"].get(VERSION)
    require(isinstance(files, list) and any(f.get("yanked") is False for f in files),
            "APPROVED_STABLE_RELEASE_UNAVAILABLE")


def validate_artifact(metadata):
    require(canonicalize_name(metadata["info"]["name"]) == "twisted" and
            metadata["info"]["version"] == VERSION, "ARTIFACT_IDENTITY")
    require(metadata.get("vulnerabilities") == [], "ADVISORY_METADATA_RECONCILIATION_REQUIRED")
    wheels = [f for f in metadata["urls"] if f["filename"] == WHEEL_NAME]
    require(len(wheels) == 1, "EXACT_WHEEL_MISSING")
    wheel = wheels[0]
    require(wheel["packagetype"] == "bdist_wheel" and wheel["yanked"] is False, "WHEEL_UNAVAILABLE")
    require(wheel["digests"]["sha256"] == WHEEL_SHA256, "ARTIFACT_DIGEST_CHANGED")
    require(urlsplit(wheel["url"]).scheme == "https" and
            urlsplit(wheel["url"]).hostname == "files.pythonhosted.org", "ARTIFACT_ORIGIN")
    require(SpecifierSet(wheel["requires_python"]).contains("3.13.15"), "ARTIFACT_PYTHON")
    return wheel


def validate_installed_wheel(raw, distribution):
    require(hashlib.sha256(raw).hexdigest() == WHEEL_SHA256, "DOWNLOADED_ARTIFACT_DIGEST")
    with zipfile.ZipFile(BytesIO(raw)) as archive:
        members = [n for n in archive.namelist() if n.startswith("twisted/") and not n.endswith("/")]
        require(members and all(".." not in Path(n).parts for n in members), "WHEEL_LAYOUT")
        for member in members:
            require(distribution.locate_file(member).read_bytes() == archive.read(member),
                    "INSTALLED_ARTIFACT_DIFFERS_FROM_APPROVED_WHEEL")


def validate_provenance(provenance):
    require(isinstance(provenance, dict), "PROVENANCE_SCHEMA")
    bundles = provenance.get("attestation_bundles")
    require(isinstance(bundles, list) and len(bundles) == 1, "PROVENANCE_MISSING_OR_CHANGED")
    require(bundles[0].get("publisher") == {
        "environment": "release", "kind": "GitHub", "repository": "twisted/twisted", "workflow": "test.yaml",
    }, "PROVENANCE_PUBLISHER_MISMATCH")
    require(isinstance(bundles[0].get("attestations"), list) and bundles[0]["attestations"],
            "PROVENANCE_ATTESTATION_MISSING")


def verify_provenance(attestation_bin, provenance, raw):
    validate_provenance(provenance)
    require(isinstance(attestation_bin, str) and attestation_bin, "PROVENANCE_VERIFIER_REQUIRED")
    with tempfile.TemporaryDirectory(prefix="diagnosys-provenance-") as directory:
        wheel = Path(directory) / WHEEL_NAME
        evidence = Path(directory) / "provenance.json"
        wheel.write_bytes(raw)
        evidence.write_text(json.dumps(provenance))
        try:
            result = subprocess.run([attestation_bin, "verify", "pypi", "--repository",
                                     "https://github.com/twisted/twisted", "--provenance-file", str(evidence), str(wheel)],
                                    capture_output=True, text=True, timeout=180)
        except (OSError, subprocess.TimeoutExpired):
            raise ValueError("PROVENANCE_VERIFICATION_UNKNOWN") from None
        require(result.returncode == 0, "PROVENANCE_CRYPTOGRAPHIC_VERIFICATION_FAILED")
        require("OK: " + wheel.name in (result.stdout + "\n" + result.stderr).splitlines(),
                "PROVENANCE_VERIFIER_SUCCESS_RECEIPT_MISSING")


def carried_artifact(directory):
    """Reuse only the exact owner-approved signature proof; never redownload it."""
    directory = Path(directory)
    receipt_raw = (directory / "gate4-retry-result.json").read_bytes()
    proof_raw = (directory / "06_provenance_receipt.json").read_bytes()
    require(hashlib.sha256(receipt_raw).hexdigest() == GATE4_RECEIPT_SHA256,
            "GATE4_RECEIPT_IDENTITY_CHANGED")
    require(hashlib.sha256(proof_raw).hexdigest() == GATE4_PROVENANCE_RECEIPT_SHA256,
            "GATE4_PROVENANCE_RECEIPT_CHANGED")
    receipt, proof = parse_json(receipt_raw), parse_json(proof_raw)
    require(receipt["status"] == proof["status"] == "PASS" and receipt["gate"] == 4 and
            receipt["artifact_verified"] is True and receipt["provenance_verified"] is True and
            receipt["tls_certificate_verification"] is True and receipt["hostname_verification"] is True and
            proof["cryptographic_verification"] is True and proof["wheel_sha256"] == WHEEL_SHA256,
            "GATE4_PROOF_NOT_COMPLETE")
    provenance_raw = (directory / "official-provenance.json").read_bytes()
    require(hashlib.sha256(provenance_raw).hexdigest() == proof["provenance_sha256"],
            "GATE4_PROVENANCE_BYTES_CHANGED")
    validate_provenance(parse_json(provenance_raw))
    raw = (directory / WHEEL_NAME).read_bytes()
    require(hashlib.sha256(raw).hexdigest() == WHEEL_SHA256, "GATE4_ARTIFACT_BYTES_CHANGED")
    return raw


def locked_versions():
    result = {}
    for line in (ROOT / "requirements/phase5.lock.txt").read_text().splitlines():
        require(line.count("==") == 1 and not line.startswith(("-", "#")), "LOCK_NOT_EXACT")
        name, version = line.split("==")
        name = canonicalize_name(name)
        require(name not in result, "DUPLICATE_LOCK_PACKAGE")
        parsed = Version(version)
        require(not (parsed.is_prerelease or parsed.is_devrelease), "UNAPPROVED_PRERELEASE")
        result[name] = version
    require(result.get("twisted") == VERSION, "LOCK_TWISTED_DRIFT")
    return result


def classify_audit(report, installed, expected):
    require(isinstance(report, dict) and set(report) <= {"dependencies", "fixes"}, "AUDIT_SCHEMA")
    require(isinstance(report.get("dependencies"), list) and report["dependencies"], "AUDIT_EMPTY")
    require(report.get("fixes", []) == [], "AUDIT_FIXES_NOT_PERMITTED")
    require(installed.get("twisted") == VERSION, "INSTALLED_TWISTED_VERSION_CHANGED")
    require({n: v for n, v in installed.items() if n != "pip"} == expected, "INSTALLED_LOCK_DRIFT")
    names, groups = set(), []
    raw = 0
    known_ids = set(ADVISORIES) | set(ADVISORIES.values())
    metadata_issue = False
    for dependency in report["dependencies"]:
        require(isinstance(dependency, dict) and not dependency.get("skip_reason"), "AUDIT_SKIPPED_PACKAGE")
        name = canonicalize_name(dependency["name"])
        require(name not in names, "AUDIT_DUPLICATE_PACKAGE")
        names.add(name)
        require(dependency["version"] == installed.get(name), "AUDIT_INSTALLED_VERSION_DRIFT")
        require(isinstance(dependency.get("vulns"), list), "AUDIT_MISSING_FINDINGS")
        for finding in dependency["vulns"]:
            require(isinstance(finding.get("id"), str) and finding["id"], "AUDIT_FINDING_ID")
            aliases = finding.get("aliases", [])
            require(isinstance(aliases, list) and all(isinstance(a, str) and a for a in aliases),
                    "AUDIT_ALIAS_SCHEMA")
            ids = {finding["id"], *aliases}
            raw += 1
            metadata_issue |= name == "twisted" and bool(ids & known_ids)
            merged = set(ids)
            retained = []
            for group_name, group_ids in groups:
                if group_name == name and group_ids & merged:
                    merged |= group_ids
                else:
                    retained.append((group_name, group_ids))
            groups = retained + [(name, merged)]
    require(names == set(installed), "AUDIT_MISSING_OR_EXTRA_PACKAGES")
    return {"raw": raw, "canonical": len(groups), "duplicates": raw - len(groups),
            "approved": 0, "unapproved": len(groups), "metadata_reconciliation": metadata_issue}


def fetch_bytes(url, limit):
    require(urlsplit(url).scheme == "https" and urlsplit(url).hostname in
            {"api.github.com", "pypi.org", "files.pythonhosted.org"}, "UPSTREAM_ORIGIN")
    request = urllib.request.Request(url, headers={"Accept": "application/json",
                                                 "User-Agent": "DiagnoSys-exact-stable-security-gate"})
    try:
        with urllib.request.urlopen(request, timeout=45) as response:
            require(response.url == url, "UPSTREAM_REDIRECT_REQUIRES_REVIEW")
            data = response.read(limit + 1)
            require(len(data) <= limit, "UPSTREAM_RESPONSE_LIMIT")
            return data
    except OSError:
        raise ValueError("UPSTREAM_NETWORK_UNKNOWN") from None


def fetch_json(url):
    return parse_json(fetch_bytes(url, 8 * 1024 * 1024))


def execute_audit(audit_bin):
    environment = {k: v for k, v in os.environ.items() if not k.startswith("PIP_AUDIT_")}
    try:
        with tempfile.TemporaryDirectory(prefix="diagnosys-audit-cache-") as directory:
            return subprocess.run([audit_bin, "--path", sysconfig.get_paths()["purelib"],
                                   "--vulnerability-service", "pypi", "--cache-dir", directory,
                                   "--progress-spinner=off", "--format", "json"],
                                  capture_output=True, text=True, timeout=300, cwd=ROOT, env=environment)
    except (OSError, subprocess.TimeoutExpired):
        raise ValueError("AUDITOR_NOT_EXECUTED_OR_TIMED_OUT_UNKNOWN") from None


def evaluate_audit_result(result, installed, expected):
    require(result is not None and result.returncode in (0, 1), "AUDIT_EXECUTION_UNKNOWN")
    report = parse_json(result.stdout)
    counts = classify_audit(report, installed, expected)
    require(result.returncode == (1 if counts["raw"] else 0), "AUDIT_EXIT_STATUS_MISMATCH")
    require(not counts["metadata_reconciliation"], "ADVISORY_METADATA_RECONCILIATION_REQUIRED")
    require(counts["raw"] == 0, "UNAPPROVED_OR_UNMAPPED_AUDIT_FINDINGS")
    return report, counts


def validate_runtime_report(cases):
    require(cases and all(not any(c.find(k) is not None for k in ("skipped", "failure", "error"))
                         for c in cases), "RUNTIME_PROOF_SKIPPED_OR_FAILED")
    require(len(cases) >= 26 and len({c.attrib["name"] for c in cases}) == len(cases),
            "RUNTIME_PROOF_INCOMPLETE_OR_DUPLICATED")
    required = {"test_exact_twisted_security_fix[" + label + "]" for label in FIX_LABELS}
    required |= {"test_daphne_rejects_invalid_header_without_dispatch[" + label + "]"
                 for label in ("bare_lf", "bare_cr", "nul")}
    required.add("test_daphne_real_websocket_activity_never_loads_imap")
    require(required <= {c.attrib["name"] for c in cases}, "MISSING_RUNTIME_FIX_PROOF")


def runtime_proof():
    require(os.environ.get("DJANGO_SETTINGS_MODULE") == "exam_core.settings_test" and
            os.environ.get("TEST_DB_NAME") == "test_diagnosys_phase2" and
            os.environ.get("TEST_DB_HOST") == "localhost" and os.environ.get("TEST_DB_PORT") == "5434",
            "RUNTIME_PROOF_REQUIRES_ISOLATED_TEST_ENVIRONMENT")
    with tempfile.TemporaryDirectory(prefix="diagnosys-stable-proof-") as directory:
        receipt = Path(directory) / "tests.xml"
        subprocess.run([sys.executable, "-B", "-m", "pytest", FIX_TEST, HTTP_TEST, REACHABILITY_TEST,
                        "-q", "--runxfail", "--junitxml", str(receipt)],
                       cwd=ROOT, check=True, timeout=300)
        validate_runtime_report(list(ET.parse(receipt).iter("testcase")))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--audit-bin", required=True)
    parser.add_argument("--attestation-bin", default=os.environ.get("PYPI_ATTESTATIONS_BIN"))
    parser.add_argument("--verified-artifact-dir", default=os.environ.get("TWISTED_VERIFIED_ARTIFACT_DIR"),
                        help="Optional exact owner-approved Gate 4 evidence; arbitrary receipts are rejected.")
    args = parser.parse_args()
    policy = parse_json((ROOT / "security/twisted_stable_policy.json").read_text())
    exceptions = parse_json((ROOT / "security/advisory_exceptions.json").read_text())
    validate_policy(policy, exceptions)
    require(sys.version.split()[0] == "3.13.15", "PYTHON_VERSION")
    require(sys.flags.optimize == 0, "OPTIMIZED_PYTHON_PROBES_FORBIDDEN")
    expected = locked_versions()
    installed = {canonicalize_name(d.metadata["Name"]): d.version for d in importlib.metadata.distributions()}
    result = execute_audit(args.audit_bin)
    require(result.returncode in (0, 1), "AUDIT_EXECUTION_UNKNOWN")
    report = parse_json(result.stdout)
    print("PIP_AUDIT_RAW_REPORT=" + json.dumps(report, sort_keys=True), flush=True)
    report, counts = evaluate_audit_result(result, installed, expected)
    advisories = {key: fetch_json("https://api.github.com/advisories/" + key) for key in ADVISORIES}
    validate_upstream(advisories, fetch_json("https://pypi.org/pypi/Twisted/json"))
    wheel = validate_artifact(fetch_json("https://pypi.org/pypi/Twisted/" + VERSION + "/json"))
    if args.verified_artifact_dir:
        raw = carried_artifact(args.verified_artifact_dir)
    else:
        raw = fetch_bytes(wheel["url"], 16 * 1024 * 1024)
        provenance = fetch_json("https://pypi.org/integrity/twisted/" + VERSION + "/" + wheel["filename"] + "/provenance")
        verify_provenance(args.attestation_bin, provenance, raw)
    validate_installed_wheel(raw, importlib.metadata.distribution("Twisted"))
    runtime_proof()
    validate_policy(policy, exceptions)
    print("PIP_AUDIT_COUNTS=" + json.dumps(counts, sort_keys=True))
    print("PIP_AUDIT_APPROVED_EXCEPTIONS=0")
    print("PIP_AUDIT_UNAPPROVED_FINDINGS=0")
    print("DEPENDENCY_SECURITY_GATE=PASS")
    print("PRODUCTION_ALLOWED=NO")


if __name__ == "__main__":
    try:
        main()
    except Exception as error:
        print("DEPENDENCY_SECURITY_GATE=FAIL", file=sys.stderr)
        print("SECURITY_VALIDATION_STATUS=UNKNOWN_OR_FAILED", file=sys.stderr)
        print("FAILURE_CATEGORY=" + (str(error) if isinstance(error, ValueError) else type(error).__name__),
              file=sys.stderr)
        sys.exit(1)
