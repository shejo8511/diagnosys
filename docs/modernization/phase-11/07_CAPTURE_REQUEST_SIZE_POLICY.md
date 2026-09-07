# Capture request size policy

Legacy capture remains required. Active `streamExam.html` draws the camera's
native `videoWidth`/`videoHeight`, encodes JPEG at browser quality 0.8 and sends
the data URL as `examvideo` in multipart FormData alongside identification,
exam type and exam ID. The smaller 64x64 canvas analyzes frame freezing; it is
NOT the saved capture size. The older commented-out script is not active.
The API accepts a JSON `image` data URL. Neither workflow is migrated here.

Base64 length is `4 * ceil(binary_bytes / 3)`, about 33% overhead, plus data URL
prefix and multipart/JSON framing. Existing successful API tests use a synthetic
2x2 PNG, not a representative camera size. No clinical image was inspected.

Deterministic synthetic measurements (Pillow 12.3.0, Random(11) RGB noise;
JPEG quality 80 is an approximation, not browser-encoder equivalence):

| Dimensions / format | Binary bytes | Data URL bytes | API JSON bytes | Legacy multipart bytes |
| --- | ---: | ---: | ---: | ---: |
| 2x2 PNG | 79 | 130 | 143 | 518 |
| 1280x720 JPEG | 615812 | 821107 | 821120 | 821495 |
| 1920x1080 JPEG | 1386554 | 1848763 | 1848776 | 1849151 |

These measure transport overhead only; the tiny existing capture tests exercise
the real service. Noise probes use synthetic identity fields and save no image.
They do not prove a maximum for real cameras, 4K, alternate encoders or clinical
image-quality requirements.

CURRENT_TESTED_CAPTURE_SIZE: 2x2 PNG in existing successful service/API tests
(75 binary bytes, 122 data-URL bytes, 135 JSON bytes);
synthetic transport examples above. CURRENT_SERVER_LIMIT before Phase 11:
Django default 2621440 bytes (2.5 MiB). Previous Nginx template: `3m` (3145728).
SAFE_MINIMUM_SUPPORTED_LIMIT: preserve the existing 2621440-byte application
bound. New shared `DIAGNOSYS_MAX_BODY_BYTES` defaults to 2621440 and accepts
2621440..16777216 only. Use identical release input for renderer and Django.
Nginx accepts a synthetic whole body of exactly 2621440 and rejects 2621441 with
413; malformed/oversized settings fail startup/rendering. Unlimited is rejected.

Django's limit concerns request data, excluding uploaded-file bytes; this
capture is a data-URL text field, not a file upload. Nginx bounds the complete
body, so framing reduces usable image budget. Reference:
[DATA_UPLOAD_MAX_MEMORY_SIZE](https://docs.djangoproject.com/en/5.2/ref/settings/#data-upload-max-memory-size).

FINAL_CAPTURE_SIZE_VALUE=MANUAL_PRODUCT_DECISION_REQUIRED. Product/clinical
owner must choose supported cameras/resolutions/quality and acceptable loss;
operations must measure synthetic representative payloads, memory and latency,
then approve a bounded value and paired configuration. Values above 16 MiB need
a new engineering review, not disabling the limit. The existing rate limits,
capture concurrency/replay behavior and business logic remain unchanged.
