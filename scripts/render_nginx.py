#!/usr/bin/env python3
"""Render only reviewed placeholders; never expand Nginx's own variables."""

import argparse
import os
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from exam_core.production_contract import DEFAULT_BODY_BYTES, body_bytes, hostname, nginx_path


def render(environment):
    values = {}
    name = "DIAGNOSYS_SERVER_NAME"
    values[name] = hostname(environment.get(name, ""), name)
    for name in ("DIAGNOSYS_TLS_CERTIFICATE_PATH", "DIAGNOSYS_TLS_PRIVATE_KEY_PATH"):
        values[name] = nginx_path(environment.get(name, ""), name)
    if values["DIAGNOSYS_TLS_CERTIFICATE_PATH"] == values["DIAGNOSYS_TLS_PRIVATE_KEY_PATH"]:
        raise ValueError("Certificate and private-key paths must differ.")
    values["DIAGNOSYS_MAX_BODY_BYTES"] = str(body_bytes(environment.get(
        "DIAGNOSYS_MAX_BODY_BYTES", str(DEFAULT_BODY_BYTES)
    )))
    template = (ROOT / "deploy/nginx/diagnosys.conf.template").read_text()
    placeholders = set(re.findall(r"\$\{([A-Z_]+)\}", template))
    if placeholders != set(values):
        raise ValueError("Nginx template has unexpected or missing placeholders.")
    return re.sub(r"\$\{([A-Z_]+)\}", lambda match: values[match[1]], template)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.parse_args(argv)
    try:
        configuration = render(os.environ)
    except ValueError as error:
        parser.exit(2, f"Configuration rejected: {error}\n")
    sys.stdout.write(configuration)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
