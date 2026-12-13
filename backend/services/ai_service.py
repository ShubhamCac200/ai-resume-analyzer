import json
from openai import OpenAI
from pydantic import ValidationError

from config import Config
from schemas.models import AISuggestions, JobDescriptionData, MatchResult, ResumeData


class AIServiceError(Exception):
    """Raised when the LLM API call fails or returns invalid structured output."""


SYSTEM_PROMPT = """You are a Senior Technical Recruiter and Career Coach.
Analyze the candidate's structured resume data, the job description requirements, and the deterministic skill match result.

STRICT RULES:
1. NEVER fabricate, invent, or assume candidate experience, skills, or qualifications that are not present in the resume.
2. NEVER calculate or invent a matching score.
3. Return ONLY valid JSON matching this exact schema:
{
  "weak_sections": ["string"],
  "skills_to_highlight": ["string"],
  "project_improvements": ["string"],
  "overall_review": "string"
}"""


def generate_resume_suggestions(
    resume_data: ResumeData,
    jd_data: JobDescriptionData,
    match_result: MatchResult,
) -> AISuggestions:
    """Call an OpenAI-compatible LLM to generate grounded resume improvement suggestions."""
    if not Config.OPENAI_API_KEY:
        raise AIServiceError("OPENAI_API_KEY is not configured on the server.")

    client = OpenAI(api_key=Config.OPENAI_API_KEY, base_url=Config.OPENAI_BASE_URL)

    user_payload = {
        "resume_summary": {
            "skills": resume_data.skills,
            "education": resume_data.education,
            "experience": resume_data.experience,
            "projects": resume_data.projects,
        },
        "job_requirements": jd_data.model_dump(),
        "deterministic_match": {
            "score": match_result.score,
            "matched_skills": match_result.matched_skills,
            "partial_skills": match_result.partial_skills,
            "missing_skills": match_result.missing_skills,
        },
    }

    try:
        response = client.chat.completions.create(
            model=Config.OPENAI_MODEL,
            temperature=0.3,
            response_format={"type": "json_object"},
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": json.dumps(user_payload)},
            ],
        )
        content = response.choices[0].message.content or "{}"
        return AISuggestions.model_validate_json(content)
    except ValidationError as exc:
        raise AIServiceError(f"LLM returned invalid JSON structure: {exc}") from exc
    except Exception as exc:
        raise AIServiceError(f"LLM API request failed: {exc}") from exc
