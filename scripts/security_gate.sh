#!/usr/bin/env bash
set -euo pipefail

project_root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$project_root"

python_bin="${PYTHON_BIN:-python}"

if ! command -v "$python_bin" >/dev/null 2>&1; then
  echo "Security gate cannot find Python executable: $python_bin" >&2
  exit 2
fi

required_test_variables=(
  TEST_DB_NAME
  TEST_DB_USER
  TEST_DB_PASSWORD
  TEST_DB_HOST
  TEST_DB_PORT
  TEST_DJANGO_SECRET_KEY
)
for variable in "${required_test_variables[@]}"; do
  if [[ -z "${!variable:-}" ]]; then
    echo "Missing required security-gate variable: $variable" >&2
    exit 2
  fi
done

if [[ "$TEST_DB_NAME" != "test_diagnosys_phase2" ]]; then
  echo "Security gate requires the characterization suite's isolated database name." >&2
  exit 2
fi
if [[ "$TEST_DB_NAME" == "diagnosysdb" ]]; then
  echo "Security gate refuses the runtime database." >&2
  exit 2
fi
if [[ "$TEST_DB_HOST" != "localhost" || "$TEST_DB_PORT" != "5434" ]]; then
  echo "Security gate requires the isolated local PostgreSQL test cluster." >&2
  exit 2
fi

production_environment=(
  DJANGO_SETTINGS_MODULE=exam_core.settings_production
  DEBUG=false
  DJANGO_DEBUG=false
  DATABASE_URL=
  DIAGNOSYS_PRIVATE_BACKEND_CONFIRMED=false
  DIAGNOSYS_MAX_BODY_BYTES=2621440
  DJANGO_SECRET_KEY=phase3d-ci-synthetic-non-secret-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
  DB_NAME="$TEST_DB_NAME"
  DB_USER="$TEST_DB_USER"
  DB_PASSWORD="$TEST_DB_PASSWORD"
  DB_HOST="$TEST_DB_HOST"
  DB_PORT="$TEST_DB_PORT"
  DJANGO_ALLOWED_HOSTS=security-gate.example.invalid
  DJANGO_CSRF_TRUSTED_ORIGINS=https://security-gate.example.invalid
  RATE_LIMIT_HASH_KEY=phase9-security-gate-rate-key-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
  TRUST_PROXY_HEADERS=false
)

env "${production_environment[@]}" "$python_bin" manage.py check

deploy_output="$(env "${production_environment[@]}" "$python_bin" manage.py check --deploy 2>&1)"
printf '%s\n' "$deploy_output"
unexpected_warnings="$(printf '%s\n' "$deploy_output" | grep -o 'security[.]W[0-9][0-9][0-9]' | sort -u | grep -Ev '^(security[.]W005|security[.]W021)$' || true)"
if [[ -n "$unexpected_warnings" ]]; then
  echo "Unexpected Django deploy warning(s): $unexpected_warnings" >&2
  exit 1
fi
for accepted_warning in security.W005 security.W021; do
  if [[ "$deploy_output" != *"$accepted_warning"* ]]; then
    echo "Expected deployment-dependent warning missing: $accepted_warning" >&2
    exit 1
  fi
done

"$python_bin" -m pip check

test_environment=(
  DJANGO_SETTINGS_MODULE=exam_core.settings_test
  TEST_DB_NAME="$TEST_DB_NAME"
  TEST_DB_USER="$TEST_DB_USER"
  TEST_DB_PASSWORD="$TEST_DB_PASSWORD"
  TEST_DB_HOST="$TEST_DB_HOST"
  TEST_DB_PORT="$TEST_DB_PORT"
  TEST_DJANGO_SECRET_KEY="$TEST_DJANGO_SECRET_KEY"
)

env "${test_environment[@]}" "$python_bin" -m pytest tests/characterization/ -q
env "${test_environment[@]}" "$python_bin" -m pytest tests/security_baseline/ --runxfail --tb=no -q
env "${test_environment[@]}" "$python_bin" -m pytest tests/security_hardening/ -q
env "${test_environment[@]}" "$python_bin" -m pytest tests/ -q
env "${test_environment[@]}" "$python_bin" manage.py makemigrations --check --dry-run

echo "DIAGNOSYS_SECURITY_GATE=PASS"
