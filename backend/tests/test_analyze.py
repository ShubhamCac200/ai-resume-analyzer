import io
from unittest.mock import patch

from app import create_app
from schemas.models import AISuggestions


def test_analyze_requires_consent():
    app = create_app()
    client = app.test_client()

    data = {
        "resume": (io.BytesIO(b"%PDF-1.4\n%content"), "resume.pdf", "application/pdf"),
        "job_description": "Looking for Python and Flask.",
        "consent": "false",
    }
    response = client.post("/api/analyze", data=data, content_type="multipart/form-data")

    assert response.status_code == 400
    assert "consent" in response.get_json()["error"].lower()


@patch("routes.resume.generate_resume_suggestions")
@patch("routes.resume.extract_text_from_pdf")
def test_analyze_full_pipeline_success(mock_extract, mock_ai):
    mock_extract.return_value = (
        "Jane Doe\njane@example.com\nSkills\nPython, Flask, PostgreSQL\nProjects\nBuilt API",
        1,
    )
    mock_ai.return_value = AISuggestions(
        weak_sections=["Add metrics to your project descriptions."],
        skills_to_highlight=["Python", "Flask"],
        project_improvements=["Quantify API latency or user impact."],
        overall_review="Strong backend foundation.",
    )

    app = create_app()
    client = app.test_client()

    data = {
        "resume": (io.BytesIO(b"%PDF-1.4\n%content"), "resume.pdf", "application/pdf"),
        "job_description": "Required Skills:\nPython, Flask, Docker",
        "consent": "true",
    }
    response = client.post("/api/analyze", data=data, content_type="multipart/form-data")

    assert response.status_code == 200
    body = response.get_json()
    assert body["resume_data"]["email"] == "jane@example.com"
    assert "Python" in body["match_result"]["matched_skills"]
    assert "Docker" in body["match_result"]["missing_skills"]
    assert body["ai_suggestions"]["overall_review"] == "Strong backend foundation."
