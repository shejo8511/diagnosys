# Company and user characterization

Six tests pass for legitimate same-tenant/catalog behavior:

- the real OneToOne user/company relationship and membership/location foreign
  keys are preserved;
- user A can open the edit form for company A;
- membership ordering follows ascending cost;
- province and city AJAX endpoints return the current JSON shape;
- a non-staff user is redirected away from the global user listing;
- model ordering and catalog relationships match the current schema.

## Testability observation

`membership/list_membership.html` reverses `membership` without the `company:`
namespace and raises `NoReverseMatch` under direct rendering. The test captures
the view's ordered context through a render stub. This is a documented legacy
template defect, not fixed in Phase 2.

Cross-company company/user editing, foreign password changes, and global exam
visibility are deliberately covered only by the security baseline.
