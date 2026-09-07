# Capture characterization

Four tests pass against `guardar-captura`.

The request uses a generated 2x2 RGB PNG encoded as a valid data URL. The
server decodes it, writes a JPEG under temporary test media, creates an
`ExamSample`, and returns its current media URL.

Validated behavior:

- authenticated POST returns 200 and `success: true`;
- the sample references the expected patient, exam, type, and company;
- the stored temporary file exists and has JPEG magic bytes;
- the JSON `imageUrl` equals the saved `ImageField` URL;
- authenticated GET returns the current 405 JSON contract;
- anonymous POST redirects before creating a sample.

No camera is accessed, and no real image or media tree is used. Cross-company
exam IDs and missing CSRF rejection are separate known security failures.
