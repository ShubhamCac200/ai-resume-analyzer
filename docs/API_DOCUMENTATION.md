# API Documentation

Base URL: `http://localhost:5000/api`

## `GET /api/health`
Returns `200 OK`:
```json
{
  "status": "ok",
  "service": "ai-resume-analyzer-backend"
}
```

## `POST /api/upload-pdf`
Validates a PDF file (`multipart/form-data`, field `resume`).
- **200**: `{"message": "...", "filename": "resume.pdf", "size_bytes": 12345}`
- **400**: Missing file, wrong extension, invalid MIME type, or missing `%PDF-` header.
- **413**: File exceeds `MAX_CONTENT_LENGTH` (5 MB default).

## `POST /api/extract-text`
Validates and extracts text from a PDF (`multipart/form-data`, field `resume`).
- **200**: `{"filename": "...", "page_count": 1, "character_count": 500, "text": "..."}`
- **422**: Corrupted, encrypted, or scanned/image-only PDF.

## `POST /api/analyze`
Full analysis pipeline (`multipart/form-data` with `resume`, `job_description`, `consent`).
- **200**: Returns `filename`, `page_count`, `resume_data`, `job_data`, `match_result`, `ai_suggestions`.
- **400**: Missing fields or `consent` not `true`.
- **422**: Unreadable/scanned PDF.
- **502**: Upstream LLM API error or invalid JSON.
