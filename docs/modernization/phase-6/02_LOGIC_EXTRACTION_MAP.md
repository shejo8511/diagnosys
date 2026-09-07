# Phase 6 current logic and extraction map

This inventory records substantial live operations before extraction. Dead,
commented legacy blocks are architectural debt rather than extraction targets.

| Current location | Responsibilities | Classification | Target | Priority | Risk | Existing evidence |
| --- | --- | --- | --- | --- | --- | --- |
| `user.views.signin`, `singout`, `login_view` | parse credentials, authenticate, session login/logout, response | HTTP_ONLY + AUTHORIZATION | remain HTTP adapters | LOW | LOW | auth characterization, CSRF/logout security |
| `user.views.home` | own company lookup, enabled exam-type query, template context | QUERY + PRESENTATION | selectors where reuse is demonstrated; adapter remains | LOW | LOW | auth/startup characterization |
| `user.views.register` | validate two forms, duplicate checks, create User + Company, create user media directory | VALIDATION + WRITE_USE_CASE + FILE_IO + PRESENTATION | Company registration service; form/messages/render remain view | HIGH | HIGH | form/security gate; add direct service tests |
| `company.views.listUsers` | superuser gate, scoped/search query, pagination, rendering | AUTHORIZATION + QUERY + PRESENTATION | company selector + view pagination | MEDIUM | MEDIUM | global-list and company tests |
| `company.views.company_edit` | authorized fetch, validate forms, save Company + User, location queries | AUTHORIZATION + WRITE_USE_CASE + QUERY + PRESENTATION | company selector + atomic company-account update service | HIGH | HIGH | own/cross-tenant/admin edit security tests |
| `company.views.change_user_password` | authorized target fetch, form validation, set/hash/save password, messages | AUTHORIZATION + WRITE_USE_CASE + PRESENTATION | Company/identity password service | HIGH | HIGH | password/CSRF security suite |
| company membership/location views | validate form, single-model save, list/paginate | VALIDATION + SIMPLE_WRITE + QUERY + PRESENTATION | retain; selectors only if repeated later | LOW | MEDIUM | company characterization, CSRF tests |
| `patient.views.listPatientExam` | company context, authorized exam query/search, pagination | AUTHORIZATION + QUERY + PRESENTATION | patient/exam selector + view pagination | MEDIUM | MEDIUM | patient tenant list tests |
| `patient.views.search_patient_ajax` | identification parsing, authorized lookup, JSON projection | HTTP_ONLY + AUTHORIZATION + QUERY | patient selector + JSON adapter | MEDIUM | MEDIUM | patient isolation tests |
| `patient.views.calatorAge` | birthday-to-age rule | BUSINESS_RULE | `patient.services.calculate_age` with compatibility import | MEDIUM | LOW | patient characterization |
| `patient.views.createPatient` | tenant duplicate lookup and patient create | WRITE_USE_CASE + BUSINESS_RULE | authorized patient service | HIGH | HIGH | patient characterization and derived-company security |
| `patient.views.createPatientExam` | same-day exam duplicate lookup/create | WRITE_USE_CASE + BUSINESS_RULE | Exam service | HIGH | HIGH | exam reuse characterization |
| `patient.views.savePatientImg` | coherent ExamSample creation; catches all errors | WRITE_USE_CASE | Exam sample service; compatibility shim only | HIGH | HIGH | sample relation/capture/security tests |
| `exam.views.listExams`, `detailExams` | tenant-scoped exam/sample queries and template context | AUTHORIZATION + QUERY + PRESENTATION | exam selectors + view context | MEDIUM | HIGH | exam detail/list tenant security |
| `exam.views.videoStream`, `streamExam` | parse patient/exam input, create/reuse patient/exam, create folder, render capture adapter | VALIDATION + WRITE_USE_CASE + FILE_IO + PRESENTATION | atomic start-exam service returning structured result | HIGH | HIGH | stream characterization, company-derivation security, CSRF |
| `exam.views.guardar_captura` | authorize graph, decode base64, image conversion, path/name, file write, sample write, JSON | AUTHORIZATION + VALIDATION + FILE_IO + WRITE_USE_CASE + PRESENTATION | capture service returning sample/result; JSON remains view | HIGH | CRITICAL | capture characterization and pre-processing denial tests |
| `exam.views.examsSelect` POST | parse selections, authorize all resources, multi-row updates, exam narrative, trigger report | VALIDATION + AUTHORIZATION + WRITE_USE_CASE + FILE_IO + PRESENTATION | atomic sample/report-state service + report generation service | HIGH | CRITICAL | sample isolation, all-or-deny, CSRF, PDF tests |
| `exam.views.examsSelect` GET | authorized exam/sample read and render context | AUTHORIZATION + QUERY + PRESENTATION | exam selectors + view | MEDIUM | HIGH | report selection access tests |
| `exam.views.render_to_pdf` | load template, render xhtml2pdf, return HttpResponse | INFRASTRUCTURE + PRESENTATION | domain reporting helper returns bytes; compatibility HTTP adapter wraps bytes | HIGH | HIGH | canonical PDF contract |
| `ReportExam01.getPDF` | authorized reads, build report context/path, render/write PDF, update `exam_url`, return HttpResponse | AUTHORIZATION + QUERY + FILE_IO + WRITE_USE_CASE + PRESENTATION | HTTP-free report service + compatibility response adapter | HIGH | CRITICAL | PDF generation/authorization/media tests |
| `exam.views.abrir_pdf`, `exam.media_views.protected_media` | authorize and stream file | HTTP_ONLY + AUTHORIZATION + FILE_IO | remain delivery adapters; use scoped selectors/policies | LOW | CRITICAL | PDF/media security suite |
| `exam.consumers.VideoConsumer` | authenticate room ownership and relay messages | AUTHORIZATION + INFRASTRUCTURE | remain WebSocket adapter; no business service exists to reuse | LOW | CRITICAL | WebSocket auth/tenant/origin tests |
| templates and stream JavaScript | forms, capture transport, display | PRESENTATION | unchanged | NONE | HIGH | external behavior tests |

## Extraction order

1. architecture guardrails;
2. Company selectors/services and password/account operations;
3. Patient selectors/get-or-create service;
4. Exam selectors and start-exam service;
5. Sample/capture services;
6. report-state and report-generation separation;
7. adapters routed through the new contracts;
8. direct service/selector tests and complete security regression.

`LOGIC_EXTRACTION_MAP_STATUS = PASS`
