from schemas.models import JobDescriptionData, ResumeData
from services.matcher_service import calculate_match


def test_full_match_returns_100():
    resume = ResumeData(skills=["Python", "Flask", "PostgreSQL", "Docker"])
    jd = JobDescriptionData(required_skills=["Python", "Flask"], preferred_skills=["Docker"])

    result = calculate_match(resume, jd)

    assert result.score == 100.0
    assert result.matched_skills == ["Python", "Flask", "Docker"]
    assert result.partial_skills == []
    assert result.missing_skills == []


def test_partial_and_missing_skills_score():
    resume = ResumeData(skills=["Python", "React", "SQL"])
    jd = JobDescriptionData(
        required_skills=["Python", "Next.js", "Docker"],
        preferred_skills=["PostgreSQL"],
    )

    result = calculate_match(resume, jd)

    # Required: Python (1.0) + Next.js (0.5 via React) + Docker (0.0) = 1.5 / 3 = 0.5
    # Preferred: PostgreSQL (0.5 via SQL) = 0.5 / 1 = 0.5
    # Total = (0.5 * 0.7 + 0.5 * 0.3) * 100 = 50.0
    assert result.score == 50.0
    assert result.matched_skills == ["Python"]
    assert "Next.js" in result.partial_skills
    assert "PostgreSQL" in result.partial_skills
    assert result.missing_skills == ["Docker"]


def test_empty_jd_returns_zero_without_error():
    resume = ResumeData(skills=["Python"])
    jd = JobDescriptionData()

    result = calculate_match(resume, jd)

    assert result.score == 0.0
    assert result.matched_skills == []
