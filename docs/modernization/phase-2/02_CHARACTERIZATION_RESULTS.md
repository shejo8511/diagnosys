# Characterization results

## Final result

`tests/characterization/`: **51 passed, 0 failed, 0 skipped, 0 xfailed**.

| Area | Tests | Result |
| --- | ---: | --- |
| Startup and safety | 12 | 12 passed |
| Authentication | 8 | 8 passed |
| Company/user | 6 | 6 passed |
| Patient | 7 | 7 passed |
| Exam/sample | 8 | 8 passed |
| Capture | 4 | 4 passed |
| PDF | 3 | 3 passed |
| WebSocket | 3 | 3 passed |

The suite captures legitimate current behavior without treating insecure
cross-company behavior as a contract. Desired security behavior lives only in
`tests/security_baseline/`.

## Notable legacy behavior captured

- `LOGIN_URL` is relative, so anonymous redirects are currently relative URLs.
- GET logout is allowed and resolves its named redirect to `/exam/signin/`.
- patient list and patient AJAX search are tenant-scoped.
- exam list/detail authorization is not characterized here; it is tested as a
  security requirement in the separate suite.
- the membership template has a broken un-namespaced reverse. Its view/query
  behavior is characterized by intercepting rendering; functional code and the
  template were not changed.
- the PDF helper closes an inner `HttpResponse`; PDF tests use a transactional
  database fixture so Django can reopen the connection exactly as a request
  cycle would.

## Full suite

The final combined execution collected 79 tests and completed with `57 passed,
22 xfailed, 0 unexpected failures`. The 22 xfails belong exclusively to the
desired-security suite.
