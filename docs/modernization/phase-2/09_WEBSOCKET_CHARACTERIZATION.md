# WebSocket characterization

Three characterization tests pass through the ASGI application:

- connection and clean disconnect on the current route;
- text message echo as `{"message": <original text>}`;
- group broadcast to two members using the same room name.

Current routing is:

```text
ws/exam/stream/videoStream/<word-room>/
  -> AuthMiddlewareStack
  -> VideoConsumer
  -> in-memory channel layer group video_<room>
```

Channels 3.0.5 is legacy but reachable on the frozen stack. Database-enabled
transactional tests are required because `AuthMiddlewareStack` resolves a
session asynchronously.

Authentication, tenant room authorization, and Origin validation are absent;
the three desired controls are explicit security xfails.
