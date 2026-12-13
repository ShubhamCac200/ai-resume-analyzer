# PDF Processing

## Why `pypdf`?
We selected `pypdf` because it is pure Python, has zero external system dependencies (no Poppler or Tesseract required), and reliably extracts text from digital PDFs.

## Limitations
- **Scanned / Image-only PDFs**: Contain embedded images rather than text instructions. `extract_text_from_pdf()` detects when fewer than 20 characters are extracted and raises `PDFExtractionError` (`422`), informing the user that OCR is required.
- **Encrypted PDFs**: `reader.is_encrypted` is checked and returns a clean `422` error.
