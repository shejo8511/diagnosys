# Phase 3C CSRF surface

Captured before removing any exemption. Django session authentication is the
web authentication mechanism for every reachable endpoint below.

## Reproduced mutating endpoints

| Endpoint | View | Method | Current CSRF | Authentication | Tenant authorization | Frontend caller | Token available | Security test | Action |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `/company/membership/membership/` | `membership` | POST | exempt | login | global plan catalog | HTML form | `{% csrf_token %}` | membership CSRF | remove exemption; test valid form token |
| `/company/location/country/country/` | `country` | POST | exempt | login | global catalog | HTML form | `{% csrf_token %}` | parametrized location CSRF | remove exemption; test valid token |
| `/company/location/province/province/` | `province` | POST | exempt | login | global catalog | HTML form | `{% csrf_token %}` | parametrized location CSRF | remove exemption; test valid token |
| `/company/location/city/city/` | `city` | POST | exempt | login | global catalog | HTML form | `{% csrf_token %}` | parametrized location CSRF | remove exemption; test valid token |
| `/exam/type_exam/type_exam_edit/<id>/` | `type_exam_edit` | POST | exempt | login | global exam-type catalog | HTML form | `{% csrf_token %}` | exam-type edit CSRF | remove exemption; test valid token |
| `/exam/guardar-captura/` | `guardar_captura` | POST | exempt | login | authorized PatientExam and canonical relations | XHR/FormData | `X-CSRFToken` already sent from rendered token | capture CSRF | remove exemption; test valid header |
| `/exam/stream/videoStream/` | `videoStream` | POST | exempt | login | Company derived from authenticated user | legacy HTML form path | home form has `{% csrf_token %}` | videoStream CSRF | remove exemption; test valid form token |
| `/exam/stream/streamExam/` | `streamExam` | POST | exempt | login | Company derived from authenticated user | current home HTML form | `{% csrf_token %}` | streamExam CSRF | remove exemption; test valid form token |
| `/exam/reports/examsSelect/` | `examsSelect` | POST | exempt | login | authorized Exam and full Sample set | HTML form | `{% csrf_token %}` | selection CSRF | remove exemption; test valid form token |

These nine test executions correspond exactly to the nine remaining CSRF
failures; the location test is parametrized into three executions.

## Exempt but non-mutating or unreachable surfaces

| Endpoint | View | Method/reachability | Current CSRF | Authentication | Caller | Action |
| --- | --- | --- | --- | --- | --- | --- |
| `/company/listUsers/` | `listUsers` | GET list | exempt | login plus legacy staff check | navigation | remove unnecessary exemption; separately harden global list |
| `/exam/cancel/` | `cancel` | GET redirect | exempt | login | legacy form button | remove unnecessary exemption |
| `/exam/stream/listExams/` | `listExams` | GET list | exempt | login + tenant queryset | navigation | remove unnecessary exemption |
| `/exam/stream/detailExams/<id>/` | `detailExams` | GET detail | exempt | login + tenant queryset | navigation | remove unnecessary exemption |
| shadowed `/exam/reports/reportExam01/` | `saveExams` | unreachable duplicate; redirect only | exempt | login | none | remove shadowed URL and exemption |
| no URL | `guardar_select_diagnostic` | unreachable; parses JSON only | exempt | login | none | remove unnecessary exemption; retain unreachable function |

## Already protected mutations

- Company/User edit forms contain `{% csrf_token %}` and are not exempt.
- Password change contains `{% csrf_token %}`, uses POST-only, and is not
  exempt.
- TypeExam create contains `{% csrf_token %}` and is not exempt.
- Sign-in/register/API login have no explicit exemption in project view code.
  DRF/API redesign remains outside Phase 3C.

## Additional session mutation

Logout was not one of the nine known xfails and had no explicit exemption, but
it mutated the authenticated session through GET. Phase 3C changed it to an
authenticated POST-only view and replaced the navigation link with a
CSRF-token form. Authenticated GET now returns 405, POST without CSRF returns
403 without clearing the session, and valid-token POST logs out and redirects
to canonical `/user/signin/`.

## Target invariant

Project view exemption count after Phase 3C: `0`. Every legitimate HTML form
or capture XHR already has a standard token source; no hardcoded token, relaxed
cookie policy, or token-disclosure endpoint is required.

## Implemented result

- Explicit `@csrf_exempt` inventory: `15 -> 0`.
- The nine known missing-token writes now return 403 and preserve database and
  file state.
- Ten matching valid-token executions pass: four catalogs, selection,
  TypeExam edit, capture, videoStream, streamExam, and logout.
- Existing form tokens and the capture `X-CSRFToken` header were sufficient;
  no CSRF cookie or middleware setting changed.
- The four catalog positive flows exposed legacy unnamespaced template URLs.
  Those URLs and the Membership success redirect now use the existing
  `company:` namespace. This was required to prove the legitimate operation,
  not a visual/template redesign.

`Client(enforce_csrf_checks=True)` supplies both denial and positive-flow
evidence. The final CSRF/security file result is 29 passed.
