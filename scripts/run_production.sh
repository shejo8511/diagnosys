#!/usr/bin/env bash
set -euo pipefail
project_root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$project_root"
python_bin="${PYTHON_BIN:-python}"
if [[ "${DJANGO_SETTINGS_MODULE:-exam_core.settings_production}" != "exam_core.settings_production" ]]; then
  echo "Production launcher requires exam_core.settings_production." >&2
  exit 2
fi
export DJANGO_SETTINGS_MODULE=exam_core.settings_production
unset GUNICORN_CMD_ARGS
if [[ $# != 1 ]]; then
  echo "Usage: run_production.sh http|asgi|check" >&2
  exit 2
fi
case "$1" in
  http) exec "$python_bin" -m gunicorn -c deploy/gunicorn.conf.py exam_core.wsgi:application ;;
  asgi) exec "$python_bin" -m daphne -b 127.0.0.1 -p 8001 --access-log /dev/null --verbosity 0 exam_core.asgi:application ;;
  check) exec "$python_bin" manage.py check --deploy ;;
  *) echo "Unknown production service; use http|asgi|check." >&2; exit 2 ;;
esac
