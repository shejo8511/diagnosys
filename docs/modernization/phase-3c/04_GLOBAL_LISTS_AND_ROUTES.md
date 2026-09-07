# Phase 3C global lists and route security

## Remaining list inventory

| Surface | Classification | Phase 3C result |
| --- | --- | --- |
| Patient list/search | tenant clinical | already scoped by Phase 3B; preserved |
| Exam list/detail | tenant clinical | already scoped by Phase 3B; preserved |
| Company/User list (`listUsers`) | platform-wide tenant directory | superuser only; normal and staff actors receive 404 |
| Membership | global commercial catalog | tenant scoping not applicable |
| Country/Province/City | shared location catalogs | tenant scoping not applicable |
| TypeExam | shared examination catalog | tenant scoping not applicable |

`listUsers` now obtains its queryset through `companies_manageable_by`. Only a
superuser can enter the global-list view. `is_staff` alone no longer exposes
every Company, and search is applied after the authorization scope.

## Removed route surfaces

- Removed the nested `include('user.urls')` from `exam.urls`. Legacy aliases
  such as `/exam/signin/`, `/exam/register/`, `/exam/api/login/`, and
  `/exam/home/` no longer resolve.
- Removed the separate `/exam/home/` alias. `/user/signin/` is the canonical
  sign-in reverse after logout.
- Removed the second exact `/exam/reports/reportExam01/` pattern that was
  permanently shadowed by `ReportExam01.as_view()`.
- Removed `/company/exams/list_exams/`, which targeted an empty `pass` view.

Resolver regressions prove the legacy aliases return no match and the report
path resolves only to `ReportExam01`. No reachable clinical authorization
endpoint was replaced by an equivalent legacy bypass.

The root authenticated home and `/user/` home aliases call the same protected
view and do not offer different authorization. Unrouted legacy functions were
not exposed or broadly refactored.
