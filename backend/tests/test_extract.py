import io
from unittest.mock import MagicMock, patch
from pypdf import PdfWriter

from app import create_app


def _make_blank_pdf_bytes() -> bytes:
    writer = PdfWriter()
    writer.add_blank_page(width=200, height=200)
    buf = io.BytesIO()
    writer.write(buf)
    return buf.getvalue()


def test_extract_text_from_scanned_or_blank_pdf_returns_422():
    app = create_app()
    client = app.test_client()

    pdf_bytes = _make_blank_pdf_bytes()
    data = {"resume": (io.BytesIO(pdf_bytes), "scanned.pdf", "application/pdf")}
    response = client.post("/api/extract-text", data=data, content_type="multipart/form-data")

    assert response.status_code == 422
    assert "scanned or image-only PDF" in response.get_json()["error"]


def test_extract_text_from_corrupted_pdf_returns_422():
    app = create_app()
    client = app.test_client()

    data = {"resume": (io.BytesIO(b"%PDF-1.4\ncorrupted-garbage"), "bad.pdf", "application/pdf")}
    response = client.post("/api/extract-text", data=data, content_type="multipart/form-data")

    assert response.status_code == 422
    assert "Could not read PDF file" in response.get_json()["error"]


@patch("services.pdf_service.PdfReader")
def test_extract_text_success(mock_reader_cls):
    mock_page = MagicMock()
    mock_page.extract_text.return_value = "Jane Doe\njane@example.com\nPython, Flask, TypeScript"
    mock_reader = MagicMock()
    mock_reader.is_encrypted = False
    mock_reader.pages = [mock_page]
    mock_reader_cls.return_value = mock_reader

    app = create_app()
    client = app.test_client()

    data = {"resume": (io.BytesIO(b"%PDF-1.4\n%valid"), "resume.pdf", "application/pdf")}
    response = client.post("/api/extract-text", data=data, content_type="multipart/form-data")

    assert response.status_code == 200
    body = response.get_json()
    assert body["filename"] == "resume.pdf"
    assert body["page_count"] == 1
    assert "Jane Doe" in body["text"]
