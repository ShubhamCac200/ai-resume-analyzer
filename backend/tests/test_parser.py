from services.parser_service import parse_resume_text

SAMPLE_RESUME = """
Aarav Sharma
aarav.sharma@example.com | +1 (415) 555-0192

Skills
Python, Flask, TypeScript, Next.js, PostgreSQL, Docker, Pytest

Work Experience
Backend Intern at Acme Corp (2025)
Built REST API endpoints using Flask and PostgreSQL.

Projects
AI Resume Analyzer
Built a full-stack app with Next.js, Tailwind CSS, and Python.

Education
B.Tech in Computer Science, XYZ University (2022 - 2026)
"""


def test_parse_resume_text_extracts_all_fields():
    result = parse_resume_text(SAMPLE_RESUME)

    assert result.name == "Aarav Sharma"
    assert result.email == "aarav.sharma@example.com"
    assert result.phone == "+1 (415) 555-0192"
    assert "Python" in result.skills
    assert "Flask" in result.skills
    assert "TypeScript" in result.skills
    assert "Next.js" in result.skills
    assert any("Acme Corp" in item for item in result.experience)
    assert any("AI Resume Analyzer" in item for item in result.projects)
    assert any("XYZ University" in item for item in result.education)
