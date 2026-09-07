# Phase 6 final module dependency graph

Arrows identify an allowed dependency from consumer to provider.

```mermaid
flowchart TD
    HTTP[HTTP adapters<br/>user/company/patient/exam views]
    WS[WebSocket adapter<br/>exam.consumers]
    FORM[Django forms]

    CS[company.selectors]
    CVS[company.services]
    PS[patient.selectors]
    PVS[patient.services]
    ES[exam.selectors]
    EXS[exam.services.exams]
    SS[exam.services.samples]
    CAP[exam.services.capture]
    REP[exam.services.reports]
    PDF[exam.reporting infrastructure]

    CP[company.authorization]
    PP[patient.authorization]
    ID[Django auth / Identity]
    CM[Company-owned models]
    PM[Patient model]
    EM[Exam-owned concepts<br/>TypeExam / PatientExam / ExamSample]

    HTTP --> FORM
    HTTP --> CS
    HTTP --> PS
    HTTP --> ES
    HTTP --> CVS
    HTTP --> PVS
    HTTP --> EXS
    HTTP --> SS
    HTTP --> CAP
    HTTP --> REP
    WS --> CP

    CS --> CP
    CVS --> CP
    PS --> PP
    PVS --> CP
    ES --> PP
    EXS --> CS
    EXS --> PP
    EXS --> PVS
    EXS --> ES
    SS --> ES
    CAP --> ES
    CAP --> SS
    REP --> ES
    REP --> PDF

    CP --> ID
    CP --> CM
    PP --> CP
    PP --> PM
    PP --> EM
```

## Enforced direction

- adapters may compose domains and translate domain/model exceptions to HTTP;
- selectors depend on policy/model layers and never mutate;
- protected write services reauthorize instead of trusting adapter-supplied
  models or identifiers;
- focused exam services may depend on lower-level Company and Patient
  capabilities; Company/Patient services do not depend back on exam services;
- reporting infrastructure may use the template loader and xhtml2pdf, while
  application services remain HTTP-free;
- no service, selector, or authorization module imports a view.

## Preserved exceptions

- `PatientExam` and `ExamSample` are conceptually Exam-owned but physically
  remain in `patient.models`; moving them would alter app labels, tables and
  migration history.
- the historical `user` adapter composes Company and TypeExam catalog data.
- compatibility functions remain in `patient.views` and `exam.views` because
  existing callers/tests import them; they delegate to the new boundary.
- catalog CRUD views and inactive legacy report/download helpers have not been
  rewritten. They are not dependencies of the new service layer.
- Channels remains a policy-protected transport adapter and has no clinical
  database mutation to extract.

All expected new modules import successfully in one process, and the AST
boundary suite detects no new circular dependency.

`FINAL_DEPENDENCY_GRAPH_STATUS = PASS`
