from services.parser_service import parse_job_description

SAMPLE_JD = """
Required Skills:
- Strong experience with Python, Flask, and PostgreSQL
- Familiar with REST API and Git

Preferred Skills:
- Experience with Docker, Next.js, and TypeScript

Qualifications:
- Bachelor's degree in Computer Science or equivalent
"""


def test_parse_job_description_with_sections():
    jd = parse_job_description(SAMPLE_JD)

    assert "Python" in jd.required_skills
    assert "Flask" in jd.required_skills
    assert "PostgreSQL" in jd.required_skills
    assert "Docker" in jd.preferred_skills
    assert "Next.js" in jd.preferred_skills
    assert any("Bachelor's degree" in q for q in jd.qualifications)


def test_parse_job_description_without_headers_falls_back_to_required():
    jd = parse_job_description("Looking for a developer skilled in Python, React, and SQL.")

    assert "Python" in jd.required_skills
    assert "React" in jd.required_skills
    assert "SQL" in jd.required_skills
    assert jd.preferred_skills == []
