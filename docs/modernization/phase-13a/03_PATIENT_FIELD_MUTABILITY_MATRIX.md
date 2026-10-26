# Patient field mutability

| Model field | Classification | PATCH policy |
| --- | --- | --- |
| id | IMMUTABLE | Reject |
| identification | MUTABLE | Existing max 10 and transport normalization |
| full_name | MUTABLE | Existing max 1000 and transport normalization |
| birthday | MUTABLE | Existing non-null DateField API validation |
| company | SERVER_CONTROLLED | Immutable ownership, reject client input |
| age | SERVER_DERIVED | Recompute only when birthday changes; reject client input |
| create_by | SERVER_CONTROLLED | Preserve |
| date_creation | SERVER_CONTROLLED | Preserve on update |
| update_by | SERVER_CONTROLLED | Set authenticated actor on real mutation |
| date_updated | SERVER_CONTROLLED | Advance on real mutation only |
| enabled | OUT_OF_SCOPE | Reject |
| lock_version | SERVER_CONTROLLED | Additive integer, default 0, editable=False |

Reverse Exam/Sample and capture/report/media relationships are OUT_OF_SCOPE.
Unknown fields, aliases such as company_id/tenant/user, and all read-only fields
produce structured 400 errors. No client relationship assignment is supported.
