# Flask File Upload Guide

## How `multipart/form-data` Works
When a browser sends a file, it encodes the request body into parts separated by a boundary string. Flask parses these parts into:
- `request.files`: Binary file uploads (`FileStorage` objects).
- `request.form`: Text fields (like `job_description` and `consent`).

## 4-Layer Validation in `pdf_service.py`
1. **Filename sanitization**: `werkzeug.utils.secure_filename()` strips path traversal characters.
2. **Extension & MIME type**: Checks `.pdf` and `application/pdf`.
3. **Magic bytes**: Reads the first 5 bytes to confirm `%PDF-`, then calls `stream.seek(0)`.
4. **Size limit**: `MAX_CONTENT_LENGTH` (5 MB) triggers `413 RequestEntityTooLarge`.

## Temporary File Cleanup
`save_temp_pdf()` writes to `tempfile.NamedTemporaryFile(delete=False, suffix=".pdf")`, and the route's `finally:` block always runs `os.remove(temp_path)`.
