#!/usr/bin/env bash
set -euo pipefail

project_root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$project_root"

python_bin="${PYTHON_BIN:-.venv-phase5-verify/bin/python}"
pip_audit_bin="${PIP_AUDIT_BIN:-.venv-phase5-audit/bin/pip-audit}"
attestation_bin="${PYPI_ATTESTATIONS_BIN:-.venv-phase13a-attestations/bin/pypi-attestations}"
fresh_database="test_diagnosys_phase9_fresh"
fresh_database_created=0

required_variables=(
  TEST_DB_NAME
  TEST_DB_USER
  TEST_DB_PASSWORD
  TEST_DB_HOST
  TEST_DB_PORT
  TEST_DJANGO_SECRET_KEY
)
for variable in "${required_variables[@]}"; do
  if [[ -z "${!variable:-}" ]]; then
    echo "Missing required preproduction-gate variable: $variable" >&2
    exit 2
  fi
done

if [[ "$TEST_DB_NAME" != "test_diagnosys_phase2" ]]; then
  echo "Preproduction gate requires test_diagnosys_phase2 for regression suites." >&2
  exit 2
fi
if [[ "$TEST_DB_HOST" != "localhost" || "$TEST_DB_PORT" != "5434" ]]; then
  echo "Preproduction gate requires the isolated local PostgreSQL cluster." >&2
  exit 2
fi
for executable in "$python_bin" "$pip_audit_bin" "$attestation_bin" psql createdb dropdb npm docker; do
  if ! command -v "$executable" >/dev/null 2>&1; then
    echo "Preproduction gate cannot find executable: $executable" >&2
    exit 2
  fi
done

if find . \
  -path './.git' -prune -o \
  -path './.venv*' -prune -o \
  -path './frontend/node_modules' -prune -o \
  -path './media' -prune -o \
  -type f \( \
    -name '*.pem' -o \
    -name '*.key' -o \
    -name '*.crt' -o \
    -name '*.cer' -o \
    -name '*.p12' -o \
    -name '*.pfx' \
  \) -print \
  | grep -q .; then
  echo "Private-key material exists inside the project tree." >&2
  exit 1
fi

cleanup_fresh_database() {
  if [[ "$fresh_database_created" == "1" ]]; then
    dropdb \
      --host="$TEST_DB_HOST" \
      --port="$TEST_DB_PORT" \
      --username="$TEST_DB_USER" \
      "$fresh_database"
    fresh_database_created=0
  fi
}
trap cleanup_fresh_database EXIT

existing_fresh_database="$(
  psql \
    --host="$TEST_DB_HOST" \
    --port="$TEST_DB_PORT" \
    --username="$TEST_DB_USER" \
    --dbname=postgres \
    --tuples-only \
    --no-align \
    --command="SELECT count(*) FROM pg_database WHERE datname = '$fresh_database';"
)"
if [[ "$existing_fresh_database" != "0" ]]; then
  echo "Refusing to replace pre-existing database: $fresh_database" >&2
  exit 2
fi

createdb \
  --host="$TEST_DB_HOST" \
  --port="$TEST_DB_PORT" \
  --username="$TEST_DB_USER" \
  "$fresh_database"
fresh_database_created=1

fresh_environment=(
  DJANGO_SETTINGS_MODULE=exam_core.settings_test
  TEST_DB_NAME="$fresh_database"
  TEST_DB_USER="$TEST_DB_USER"
  TEST_DB_PASSWORD="$TEST_DB_PASSWORD"
  TEST_DB_HOST="$TEST_DB_HOST"
  TEST_DB_PORT="$TEST_DB_PORT"
  TEST_DJANGO_SECRET_KEY="$TEST_DJANGO_SECRET_KEY"
)
env "${fresh_environment[@]}" "$python_bin" manage.py migrate --noinput
env "${fresh_environment[@]}" "$python_bin" manage.py check
cleanup_fresh_database

test_environment=(
  DJANGO_SETTINGS_MODULE=exam_core.settings_test
  TEST_DB_NAME="$TEST_DB_NAME"
  TEST_DB_USER="$TEST_DB_USER"
  TEST_DB_PASSWORD="$TEST_DB_PASSWORD"
  TEST_DB_HOST="$TEST_DB_HOST"
  TEST_DB_PORT="$TEST_DB_PORT"
  TEST_DJANGO_SECRET_KEY="$TEST_DJANGO_SECRET_KEY"
)

env "${test_environment[@]}" "$python_bin" -m pytest \
  tests/audit/ tests/rate_limit/ tests/deployment/ -q
env "${test_environment[@]}" "$python_bin" manage.py check
env "${test_environment[@]}" "$python_bin" manage.py makemigrations --check --dry-run

env \
  PYTHON_BIN="$python_bin" \
  TEST_DB_NAME="$TEST_DB_NAME" \
  TEST_DB_USER="$TEST_DB_USER" \
  TEST_DB_PASSWORD="$TEST_DB_PASSWORD" \
  TEST_DB_HOST="$TEST_DB_HOST" \
  TEST_DB_PORT="$TEST_DB_PORT" \
  TEST_DJANGO_SECRET_KEY="$TEST_DJANGO_SECRET_KEY" \
  scripts/security_gate.sh

"$python_bin" -m pip check
env "${test_environment[@]}" "$python_bin" scripts/dependency_security_gate.py \
  --audit-bin "$pip_audit_bin" --attestation-bin "$attestation_bin"

(
  cd frontend
  npm run typecheck
  npm run lint
  npm test -- --run
  npm run build
  npm audit --audit-level=high
)

bash -n scripts/run_production.sh scripts/security_gate.sh scripts/preproduction_gate.sh
"$python_bin" scripts/production_smoke.py --help >/dev/null
# Synthetic upstreams only; no certificate is generated or real service called.
"$python_bin" scripts/validate_proxy.py

check_hash() {
  local path="$1"
  local expected="$2"
  local actual
  actual="$(shasum -a 256 "$path" | awk '{print $1}')"
  if [[ "$actual" != "$expected" ]]; then
    echo "Protected migration hash mismatch: $path" >&2
    exit 1
  fi
}
check_hash company/migrations/0027_company_custom_signature_text_and_more.py c6b49f583348f6a54cd407639c472d58bbe64945716b8d9cbe3621cfcb3138d8
check_hash exam/migrations/0003_typeexam_type_exam_url.py c645a3fb426a08fb120d0647f1ca8dfb87e5ddcda6248f45a77207895d717534
check_hash exam/migrations/0004_alter_typeexam_type_exam_url.py 5a3b861e9805beef7f556b2ed78c3cf3c1d9589f4b212cbdda93e74127200627
check_hash patient/migrations/0016_alter_patient_full_name_alter_patientexam_exam_url.py 5f70d6be34a9ea3a66a581c7d990af94e1cac506c80eec3ba3efe9defb53de67
check_hash patient/migrations/0017_alter_examsample_diagnostic_alter_examsample_name_and_more.py 3d1f29604083bb8cf2018bf10c556962ed7e439d12b3e661b2dd369cb2bc9154
check_hash patient/migrations/0018_alter_examsample_url_folder_sample.py faeec60ea9215233d878a926b562a833d183a10a7dcb6dc8d822feb917a2847d
check_hash patient/migrations/0019_alter_examsample_diagnostic_alter_examsample_name_and_more.py 1b25a6a7d77365950bdbfc54cbaf268bfd7826ba46932b81efa36951fa2b2cb1
check_hash patient/migrations/0020_alter_examsample_sample_url_and_more.py fb15e1b95ed621338cd2f0ea56ff196882a5ea4986edf6fd8e8d1f86def67704
check_hash patient/migrations/0021_patientexam_additional_procedures_and_more.py 9c071cf98c9d5e3b1f24071230e1116752efe4500e85befce9ca898c720860ad
check_hash security_audit/migrations/0001_initial.py 9e0f1924f4857a4f9e22e0874bcbf934a39aee9a0437e8f269d223772f771800
check_hash security_audit/rate_limits.py c80d26e8356679599865522c25d9baea6fd19bb16aa17397efc46fb8a50f19f0
check_hash tests/rate_limit/conftest.py 805733e7aad212b5f6994152fd90a359595c80248b5d33e63c97b4324ba8ec2a
check_hash tests/rate_limit/test_clock_boundaries.py 8fac56728d69c3e7de8185782e718a70932021e39927793410af165b48e845cf
check_hash tests/rate_limit/test_endpoint_limits.py be15783c22cdd85e4b379380e6e5aa8ae5a12c7a311a2e7520844f6790b6bff0
check_hash tests/rate_limit/test_rate_limit.py 4a5bbe8c6190ca61d86c88a30ef9b773f35866f0a950a93de472897741f116c4

echo "PREPRODUCTION_AUTOMATED_GATE=PASS_WITH_EXACT_TIME_BOUND_TWISTED_RC_POLICY"
echo "PRODUCTION_ALLOWED=NO"
echo "MANUAL_PRODUCTION_ACTIONS=PENDING"
echo "MANUAL_PRODUCTION_ACTION_REQUIRED=external-secret-rotation,real-tls-certificate,real-domain-values,private-network-proof,backup-restore-drill,git-history-remediation,hsts-preload-decision,audit-retention-decision,capture-product-size-policy,authenticated-smoke-and-owner-signoff"
