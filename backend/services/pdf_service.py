import os
import tempfile
from pypdf import PdfReader
from pypdf.errors import PdfReadError
from werkzeug.datastructures import FileStorage
from werkzeug.utils import secure_filename

from config import Config


class PDFValidationError(ValueError):
    """Raised when an uploaded file fails PDF validation."""


class PDFExtractionError(Exception):
    """Raised when text cannot be extracted from a PDF (corrupted or scanned)."""


def validate_pdf_upload(file_storage: FileStorage | None) -> tuple[str, int]:
    """Validate an uploaded PDF file's name, extension, MIME type, and magic bytes.

    Args:
        file_storage: The Werkzeug FileStorage object from Flask's request.files.

    Returns:
        A tuple of (sanitized_filename, size_bytes).

    Raises:
        PDFValidationError: If the file is missing, empty, wrong type, or not a valid PDF.
    """
    if file_storage is None or not file_storage.filename:
        raise PDFValidationError("No resume file provided.")

    safe_name = secure_filename(file_storage.filename)
    if not safe_name or "." not in safe_name:
        raise PDFValidationError("Invalid filename.")

    ext = safe_name.rsplit(".", 1)[1].lower()
    if ext not in Config.ALLOWED_EXTENSIONS:
        raise PDFValidationError("Only .pdf files are allowed.")

    if file_storage.mimetype not in Config.ALLOWED_MIME_TYPES:
        raise PDFValidationError("Invalid MIME type. Expected application/pdf.")

    # Verify PDF magic bytes (%PDF-) and measure size
    header = file_storage.stream.read(5)
    if header != b"%PDF-":
        raise PDFValidationError("File is not a valid PDF (missing %PDF- header).")

    file_storage.stream.seek(0, os.SEEK_END)
    size_bytes = file_storage.stream.tell()
    file_storage.stream.seek(0)

    if size_bytes == 0:
        raise PDFValidationError("Uploaded PDF file is empty.")

    return safe_name, size_bytes


def save_temp_pdf(file_storage: FileStorage) -> str:
    """Save an uploaded PDF to a temporary file and return its path.

    The caller is responsible for deleting the file in a finally block.
    """
    tmp = tempfile.NamedTemporaryFile(delete=False, suffix=".pdf")
    try:
        file_storage.save(tmp.name)
        return tmp.name
    finally:
        tmp.close()


def extract_text_from_pdf(file_path: str) -> tuple[str, int]:
    """Extract text from all pages of a PDF file.

    Args:
        file_path: Path to the temporary PDF file on disk.

    Returns:
        A tuple of (extracted_text, page_count).

    Raises:
        PDFExtractionError: If the PDF is corrupted, encrypted, or has no selectable text.
    """
    try:
        reader = PdfReader(file_path)
        if reader.is_encrypted:
            raise PDFExtractionError("PDF is password-protected and cannot be read.")

        pages_text: list[str] = []
        for page in reader.pages:
            text = page.extract_text() or ""
            if text.strip():
                pages_text.append(text.strip())

        full_text = "\n\n".join(pages_text).strip()
        if len(full_text) < 20:
            raise PDFExtractionError(
                "No selectable text found. This appears to be a scanned or image-only PDF, which requires OCR."
            )

        return full_text, len(reader.pages)
    except PDFExtractionError:
        raise
    except (PdfReadError, Exception) as exc:
        raise PDFExtractionError(f"Could not read PDF file: {exc}") from exc
