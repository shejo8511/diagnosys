# Exact official stable artifact

- Version: `Twisted==26.10.0`.
- Wheel: `twisted-26.10.0-py3-none-any.whl`.
- SHA-256: `3732f42af218925a0fe78d6668db55853f7fb532245a89a2669babe7d3000fa8`.
- Python requirement: `>=3.10`; Python 3.13 support is declared.
- Publisher: GitHub repository `twisted/twisted`, release environment,
  `test.yaml` workflow.

Authoritative Gate 4 attempt 2 passed under Python 3.13.15 with certificate
and hostname verification enabled and zero automatic retries. Its receipt
SHA-256 is `3d79da318e4359c9ef664c2a0116e097f5b4588082f99ff20f5290c87269315f`.
The cryptographically verified provenance receipt SHA-256 is
`c7e3b750a9cf53257408454bf805e07b38ee3c6a169274513fcaa89312dea0a1`.

This phase carries that exact proof; it does not repeat Gate 4 or redownload
the wheel. A fresh environment installs the local approved wheel. The security
gate compares installed package bytes with it and checks fresh official
metadata and audits. Reuse requires both pinned receipts, the exact provenance
bytes and exact wheel hash; arbitrary success receipts cannot bypass proof.
Without this optional evidence directory, the gate retains live cryptographic
provenance verification. No insecure TLS mode or private index is introduced.

Sources: [official PyPI release](https://pypi.org/project/Twisted/26.10.0/)
and [upstream release](https://github.com/twisted/twisted/releases/tag/twisted-26.10.0).
