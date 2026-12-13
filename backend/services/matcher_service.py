from schemas.models import JobDescriptionData, MatchResult, ResumeData

SKILL_ALIASES: dict[str, str] = {
    "js": "javascript",
    "ts": "typescript",
    "py": "python",
    "postgres": "postgresql",
    "nextjs": "next.js",
    "nodejs": "node.js",
    "tailwind": "tailwind css",
}

RELATED_SKILLS: dict[str, set[str]] = {
    "next.js": {"react"},
    "react": {"next.js"},
    "postgresql": {"sql", "mysql", "sqlite"},
    "mysql": {"sql", "postgresql"},
    "sql": {"postgresql", "mysql", "sqlite"},
    "flask": {"django", "fastapi"},
    "fastapi": {"flask", "django"},
}


def normalize_skill(skill: str) -> str:
    cleaned = skill.strip().lower()
    return SKILL_ALIASES.get(cleaned, cleaned)


def _score_skill_list(
    target_skills: list[str], resume_norm: set[str]
) -> tuple[float, list[str], list[str], list[str]]:
    """Score a list of JD skills against normalized resume skills.

    Returns (average_rate, matched, partial, missing).
    """
    if not target_skills:
        return 0.0, [], [], []

    matched: list[str] = []
    partial: list[str] = []
    missing: list[str] = []
    points = 0.0

    for skill in target_skills:
        norm = normalize_skill(skill)
        if norm in resume_norm:
            matched.append(skill)
            points += 1.0
        elif RELATED_SKILLS.get(norm, set()) & resume_norm:
            partial.append(skill)
            points += 0.5
        else:
            missing.append(skill)

    return points / len(target_skills), matched, partial, missing


def calculate_match(resume: ResumeData, jd: JobDescriptionData) -> MatchResult:
    """Compute a deterministic, explainable 0-100 match score."""
    resume_norm = {normalize_skill(s) for s in resume.skills}

    req_rate, req_matched, req_partial, req_missing = _score_skill_list(
        jd.required_skills, resume_norm
    )
    pref_rate, pref_matched, pref_partial, pref_missing = _score_skill_list(
        jd.preferred_skills, resume_norm
    )

    if jd.required_skills and jd.preferred_skills:
        req_weight, pref_weight = 0.7, 0.3
    elif jd.required_skills:
        req_weight, pref_weight = 1.0, 0.0
    elif jd.preferred_skills:
        req_weight, pref_weight = 0.0, 1.0
    else:
        req_weight, pref_weight = 0.0, 0.0

    score = round((req_rate * req_weight + pref_rate * pref_weight) * 100, 1)

    return MatchResult(
        score=score,
        matched_skills=req_matched + pref_matched,
        partial_skills=req_partial + pref_partial,
        missing_skills=req_missing + pref_missing,
        score_breakdown={
            "required_weight": req_weight,
            "preferred_weight": pref_weight,
            "required_match_rate": round(req_rate * 100, 1),
            "preferred_match_rate": round(pref_rate * 100, 1),
            "formula": "score = (required_rate * required_weight + preferred_rate * preferred_weight) * 100",
        },
    )
