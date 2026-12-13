import io
from app import create_app
from config import Config


def test_upload_valid_pdf():
    app = create_app()
    client = app.test_client()

    data = {"resume": (io.BytesIO(b"%PDF-1.4\n%fake-content"), "my resume.pdf", "application/pdf")}
    response = client.post("/api/upload-pdf", data=data, content_type="multipart/form-data")

    assert response.status_code == 200
    body = response.get_json()
    assert body["filename"] == "my_resume.pdf"
    assert body["size_bytes"] > 0


def test_upload_missing_file():
    app = create_app()
    client = app.test_client()

    response = client.post("/api/upload-pdf", data={}, content_type="multipart/form-data")
    assert response.status_code == 400
    assert "Missing 'resume'" in response.get_json()["error"]


def test_upload_wrong_extension():
    app = create_app()
    client = app.test_client()

    data = {"resume": (io.BytesIO(b"hello"), "notes.txt", "text/plain")}
    response = client.post("/api/upload-pdf", data=data, content_type="multipart/form-data")

    assert response.status_code == 400
    assert "Only .pdf files are allowed" in response.get_json()["error"]


def test_upload_fake_pdf_magic_bytes():
    app = create_app()
    client = app.test_client()

    data = {"resume": (io.BytesIO(b"not-a-pdf"), "fake.pdf", "application/pdf")}
    response = client.post("/api/upload-pdf", data=data, content_type="multipart/form-data")

    assert response.status_code == 400
    assert "missing %PDF- header" in response.get_json()["error"]


def test_upload_exceeds_max_size():
    class SmallConfig(Config):
        MAX_CONTENT_LENGTH = 10

    app = create_app(SmallConfig)
    client = app.test_client()

    data = {"resume": (io.BytesIO(b"%PDF-1.4\n1234567890"), "big.pdf", "application/pdf")}
    response = client.post("/api/upload-pdf", data=data, content_type="multipart/form-data")

    assert response.status_code == 413
    assert "File too large" in response.get_json()["error"]
