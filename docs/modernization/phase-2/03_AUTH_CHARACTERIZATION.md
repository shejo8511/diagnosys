# Authentication characterization

Eight tests pass.

| Scenario | Current behavior |
| --- | --- |
| anonymous `/` | 302 to relative `user/signin/?next=/` |
| anonymous sign-in page | 200 with login form |
| valid form login | 302 and authenticated session created |
| invalid form login | 200 with `Usuario o Contraseña incorrectos` |
| authenticated user opens sign-in | 302 away from sign-in |
| GET logout | session cleared; 302 to `/exam/signin/` |
| API valid credentials | 200, `Logged in successfully`, session created |
| API invalid credentials | 400, `Invalid credentials` |
| anonymous protected patient page | relative sign-in redirect with `next` |

The phase does not change GET logout, URL naming collisions, CSRF policy,
session policy, or redirect behavior. Those are Phase 3/modernization inputs.
