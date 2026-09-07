# Phase 3C WebSocket security model

## Current architecture before remediation

| Field | Current value |
| --- | --- |
| WebSocket path | `/ws/exam/stream/videoStream/<v_name>/` |
| Consumer | `exam.consumers.VideoConsumer` |
| ASGI router | `ProtocolTypeRouter` → `AuthMiddlewareStack` → `URLRouter` |
| Current authentication use | middleware exists, but consumer never checks `scope["user"]` |
| Current Origin check | none |
| Room source | URL `v_name`, trusted directly |
| Group name | `video_<v_name>` |
| Tenant relation | none enforced |
| Browser input | template supplies the current Company user's username |
| Message input | arbitrary text frame broadcast to the selected group |

The reachable browser caller is the legacy `videoStream.html` flow. Its
`username` context renders `Company.__str__`, which is the Company's related
username. The newer local-camera `streamExam.html` capture flow does not open a
WebSocket.

## Findings

- Anonymous connections are accepted.
- Any authenticated user can choose any syntactically valid room name.
- A foreign user can join another Company's room and receive frames.
- Missing or untrusted Origin is not validated by the ASGI application.
- Group membership is added before any authorization decision.

## Target security model

```text
AllowedHostsOriginValidator(settings.ALLOWED_HOSTS)
    -> AuthMiddlewareStack(session cookie)
    -> URLRouter
    -> VideoConsumer.connect
         1. require authenticated scope user
         2. resolve v_name to Company.user.username in the database
         3. require that Company is manageable by actor
            (owner, or platform superuser; staff alone has no bypass)
         4. only then group_add and accept
```

Denied connections close before group membership, frames, or database writes.
The room name remains compatible with the existing frontend but becomes a
database-backed Company selector rather than authorization by itself.

## Required tests

- anonymous + trusted Origin: denied by consumer authentication;
- owner session + own Company room + trusted Origin: accepted and echo works;
- user B + Company A room: denied while owner remains connected, with no frame
  received by B;
- authenticated session + untrusted Origin: denied by Origin validator;
- superuser + existing Company room: accepted;
- authenticated user + nonexistent room: denied.

Channels 3.0.5, Daphne 3.0.2, the channel backend, and the wire payload are not
changed in Phase 3C.

## Implemented result

- `AllowedHostsOriginValidator` wraps the existing authentication stack and
  derives accepted origins from `ALLOWED_HOSTS`.
- The consumer rejects anonymous actors with close code 4401.
- The URL room is resolved against `Company.user.username` through
  `companies_manageable_by(actor)`; a foreign or nonexistent room closes with
  4403.
- `group_add` happens only after both checks. Disconnect only discards a group
  that was actually joined, and receive refuses an unjoined connection.
- Owner and superuser connections to an existing Company room pass. Staff has
  no special cross-tenant rule.
- Trusted-origin owner echo and group broadcast preserve the legacy payload
  contract. Untrusted Origin, anonymous, foreign tenant, and nonexistent room
  cases are denied.

The three former WebSocket xfails are normal passes. Three additional positive
and boundary regressions were added, and the three characterization flows now
authenticate into the fixture Company's authorized room.
