"""Fail-closed full audit with one owner-reviewed, expiring exception.

This is a candidate/publication gate, never production approval. No audit
findings are suppressed. Live upstream metadata and real runtime regression
tests are mandatory each time; network failure is not an exception bypass.
"""

import argparse
from datetime import datetime, timezone
import hashlib
import importlib.metadata
import json
import os
from pathlib import Path
import subprocess
import sys
import sysconfig
import urllib.request

from packaging.utils import canonicalize_name
from packaging.version import Version


ROOT = Path(__file__).resolve().parents[1]
ADVISORY = "GHSA-8pqf-f4m5-798g"
CVE = "CVE-2026-106454"
VERSION = "26.4.0"
REACHABILITY_TEST = "tests/security_hardening/test_twisted_imap_reachability.py"
UPSTREAM = {
    "affected_range": "<= 26.4.0",
    "severity": "medium",
    "cvss_score": 4.3,
    "cvss_vector": "CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:U/C:N/I:N/A:L",
    "description_sha256": "4801a8a107258dc315bb2146c338e07190f7d5ed7185a09ff6fa15c4f812a164",
}
EXPECTED = {
    "advisory": ADVISORY,
    "aliases": [CVE],
    "package": "Twisted",
    "allowed_version": VERSION,
    "component": "twisted.mail.imap4",
    "reason": "IMAP code path not reachable in DiagnoSys runtime",
    "reachability_test": REACHABILITY_TEST,
    "approved_on": "2026-10-18",
    "expires_on": "2026-11-18",
    "production_allowed": False,
    "git_publication_allowed": True,
    "owner_decision": "TIME_BOUND_NONREACHABLE_EXCEPTION",
    "reviewed_upstream": UPSTREAM,
}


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
    return json.loads(raw, object_pairs_hook=unique_object)


def validate_policy(policy, today):
    require(set(policy) == {"schema_version", "exceptions"}, "POLICY_SCHEMA")
    require(type(policy["schema_version"]) is int and policy["schema_version"] == 1, "POLICY_VERSION")
    require(policy["exceptions"] == [EXPECTED], "POLICY_NOT_EXACT_OWNER_DECISION")
    entry = policy["exceptions"][0]
    require(entry["production_allowed"] is False and entry["git_publication_allowed"] is True,
            "POLICY_PERMISSION_TYPES")
    require("2026-10-18" <= today.isoformat() < "2026-11-18", "POLICY_NOT_YET_ACTIVE_OR_EXPIRED")
    return entry


def validate_upstream(advisory, package):
    require(advisory["ghsa_id"] == ADVISORY and advisory["cve_id"] == CVE, "UPSTREAM_IDENTITY")
    require(advisory.get("withdrawn_at") is None, "UPSTREAM_WITHDRAWN")
    require(advisory["severity"] == UPSTREAM["severity"], "UPSTREAM_SEVERITY_CHANGED")
    require(advisory["cvss"] == {"score": UPSTREAM["cvss_score"], "vector_string": UPSTREAM["cvss_vector"]},
            "UPSTREAM_IMPACT_CHANGED")
    require(hashlib.sha256(advisory["description"].encode()).hexdigest() == UPSTREAM["description_sha256"],
            "UPSTREAM_DESCRIPTION_CHANGED_REVIEW_REQUIRED")
    expected_row = {"package": {"ecosystem": "pip", "name": "Twisted"},
                    "vulnerable_version_range": UPSTREAM["affected_range"],
                    "first_patched_version": None, "vulnerable_functions": []}
    require(advisory["vulnerabilities"] == [expected_row], "UPSTREAM_RANGE_OR_FIX_CHANGED")
    ids = {v["value"] for v in advisory["identifiers"]}
    require(ids == {ADVISORY, CVE}, "UPSTREAM_ALIASES_CHANGED")
    require(canonicalize_name(package["info"]["name"]) == "twisted", "RELEASE_PACKAGE_MISMATCH")
    stable = []
    for value, files in package["releases"].items():
        version = Version(value)
        if not version.is_prerelease and not version.is_devrelease and any(not f.get("yanked") for f in files):
            stable.append(version)
    require(stable and max(stable) == Version(VERSION), "STABLE_CORRECTED_RELEASE_OR_RELEASE_DRIFT")


def classify_audit(report, installed_version):
    require(isinstance(report, dict) and set(report) <= {"dependencies", "fixes"}, "AUDIT_SCHEMA")
    require(isinstance(report.get("dependencies"), list) and report["dependencies"], "AUDIT_EMPTY")
    require(report.get("fixes", []) == [], "AUDIT_FIXES_NOT_PERMITTED")
    require(installed_version == VERSION, "INSTALLED_TWISTED_VERSION_CHANGED")
    raw = approved = 0
    names = set()
    twisted_found = False
    for dependency in report["dependencies"]:
        require(isinstance(dependency, dict) and not dependency.get("skip_reason"), "AUDIT_SKIPPED_PACKAGE")
        name = canonicalize_name(dependency["name"])
        require(name not in names, "AUDIT_DUPLICATE_PACKAGE")
        names.add(name)
        require(isinstance(dependency.get("vulns"), list), "AUDIT_MISSING_FINDINGS")
        if name == "twisted":
            twisted_found = True
            require(dependency["version"] == VERSION, "AUDIT_TWISTED_VERSION_CHANGED")
        for finding in dependency["vulns"]:
            raw += 1
            ids = {finding["id"], *finding.get("aliases", [])}
            if name == "twisted" and dependency["version"] == VERSION and ids == {ADVISORY, CVE} and finding.get("fix_versions") == []:
                approved += 1
    require(twisted_found, "AUDIT_MISSING_TWISTED")
    return {"raw": raw, "approved": approved, "unapproved": raw - approved}


def fetch_json(url):
    request = urllib.request.Request(url, headers={"Accept": "application/json", "User-Agent": "DiagnoSys-exact-security-gate"})
    with urllib.request.urlopen(request, timeout=45) as response:
        require(response.url == url, "UPSTREAM_REDIRECT_REQUIRES_REVIEW")
        return parse_json(response.read())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--audit-bin", required=True)
    args = parser.parse_args()
    result = subprocess.run([args.audit_bin, "--path", sysconfig.get_paths()["purelib"],
                             "--progress-spinner=off", "--format", "json"],
                            capture_output=True, text=True, timeout=300, cwd=ROOT)
    require(result.returncode in (0, 1), "AUDIT_EXECUTION_ERROR")
    report = parse_json(result.stdout)
    # Preserve the complete, unfiltered machine-readable audit in the gate log.
    print("PIP_AUDIT_RAW_REPORT=" + json.dumps(report, sort_keys=True), flush=True)
    counts = classify_audit(report, importlib.metadata.version("Twisted"))
    print(f"PIP_AUDIT_RAW_FINDINGS={counts['raw']}", flush=True)
    require(result.returncode == (1 if counts["raw"] else 0), "AUDIT_EXIT_STATUS_MISMATCH")
    require(counts == {"raw": 1, "approved": 1, "unapproved": 0}, "UNAPPROVED_OR_UNEXPECTED_AUDIT_FINDINGS")
    policy = parse_json((ROOT / "security/advisory_exceptions.json").read_text())
    validate_policy(policy, datetime.now(timezone.utc).date())
    validate_upstream(fetch_json("https://api.github.com/advisories/" + ADVISORY),
                      fetch_json("https://pypi.org/pypi/Twisted/json"))
    require(os.environ.get("DJANGO_SETTINGS_MODULE") == "exam_core.settings_test" and
            os.environ.get("TEST_DB_NAME") == "test_diagnosys_phase2" and
            os.environ.get("TEST_DB_HOST") == "localhost" and os.environ.get("TEST_DB_PORT") == "5434",
            "REACHABILITY_REQUIRES_ISOLATED_TEST_ENVIRONMENT")
    subprocess.run([sys.executable, "-B", "-m", "pytest", REACHABILITY_TEST, "-q"],
                   cwd=ROOT, check=True, timeout=300)
    # Recheck time after runtime proof, including a run crossing the expiry boundary.
    validate_policy(policy, datetime.now(timezone.utc).date())
    print("PIP_AUDIT_APPROVED_EXCEPTIONS=1")
    print("PIP_AUDIT_UNAPPROVED_FINDINGS=0")
    print("DEPENDENCY_SECURITY_GATE=PASS_WITH_EXACT_TIME_BOUND_EXCEPTION")
    print("PRODUCTION_ALLOWED=NO")


if __name__ == "__main__":
    try:
        main()
    except Exception as error:
        # Failure details never include process environments or credential values.
        print("DEPENDENCY_SECURITY_GATE=FAIL", file=sys.stderr)
        print("FAILURE_CATEGORY=" + (str(error) if isinstance(error, ValueError) else type(error).__name__),
              file=sys.stderr)
        sys.exit(1)
