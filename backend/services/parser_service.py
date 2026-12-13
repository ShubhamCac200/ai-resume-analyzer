import re

from schemas.models import JobDescriptionData, ResumeData

EMAIL_REGEX = re.compile(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}")
PHONE_REGEX = re.compile(r"(?:\+?\d{1,3}[\s.-]?)?(?:\(?\d{3}\)?[\s.-]?)\d{3}[\s.-]?\d{4}")

# Curated baseline skill vocabulary for deterministic extraction
KNOWN_SKILLS: list[str] = [
    "Python", "JavaScript", "TypeScript", "Java", "C++", "C#", "Go", "Rust", "SQL",
    "HTML", "CSS", "Tailwind CSS", "React", "Next.js", "Node.js", "Express",
    "Flask", "Django", "FastAPI", "Spring Boot",
    "PostgreSQL", "MySQL", "SQLite", "MongoDB", "Redis",
    "Docker", "Kubernetes", "AWS", "GCP", "Azure", "Git", "GitHub", "Linux",
    "REST API", "GraphQL", "Pytest", "Jest", "CI/CD",
    "Machine Learning", "Deep Learning", "PyTorch", "TensorFlow", "Scikit-learn",
    "Pandas", "NumPy", "LLM", "OpenAI", "LangChain", "RAG",
]

SECTION_HEADERS = {
    "education": ("education", "academic", "qualifications"),
    "experience": ("experience", "work experience", "employment", "work history"),
    "projects": ("projects", "personal projects", "key projects"),
    "skills": ("skills", "technical skills", "core competencies"),
}


def extract_email(text: str) -> str | None:
    match = EMAIL_REGEX.search(text)
    return match.group(0) if match else None


def extract_phone(text: str) -> str | None:
    match = PHONE_REGEX.search(text)
    return match.group(0).strip() if match else None


def extract_name_heuristic(text: str) -> str | None:
    """Guess candidate name from the first non-empty line if it looks like a name."""
    for line in text.splitlines():
        cleaned = line.strip()
        if not cleaned:
            continue
        if "@" in cleaned or any(ch.isdigit() for ch in cleaned):
            continue
        if 1 <= len(cleaned.split()) <= 4 and len(cleaned) <= 50:
            return cleaned
    return None


def extract_skills_deterministic(text: str) -> list[str]:
    """Find known skills in text using case-insensitive boundary matching."""
    found: list[str] = []
    for skill in KNOWN_SKILLS:
        pattern = re.compile(r"(?<!\w)" + re.escape(skill) + r"(?!\w)", re.IGNORECASE)
        if pattern.search(text):
            found.append(skill)
    return found


def extract_sections(text: str) -> dict[str, list[str]]:
    """Split resume text into education, experience, and projects by section headers."""
    sections: dict[str, list[str]] = {"education": [], "experience": [], "projects": []}
    current_section: str | None = None

    for raw_line in text.splitlines():
        line = raw_line.strip()
        if not line:
            continue

        normalized = re.sub(r"[:\-_]+$", "", line).strip().lower()
        matched_header = None
        for section_key, aliases in SECTION_HEADERS.items():
            if normalized in aliases:
                matched_header = section_key
                break

        if matched_header is not None:
            current_section = matched_header if matched_header in sections else None
            continue

        if current_section in sections:
            sections[current_section].append(line)

    return sections


def parse_resume_text(text: str) -> ResumeData:
    """Extract structured ResumeData from raw resume text using deterministic Python."""
    sections = extract_sections(text)
    return ResumeData(
        name=extract_name_heuristic(text),
        email=extract_email(text),
        phone=extract_phone(text),
        skills=extract_skills_deterministic(text),
        education=sections["education"],
        experience=sections["experience"],
        projects=sections["projects"],
    )


JD_REQUIRED_HEADERS = ("required", "requirements", "required skills", "must have", "what you bring")
JD_PREFERRED_HEADERS = ("preferred", "preferred skills", "nice to have", "bonus", "good to have")
JD_QUALIFICATION_HEADERS = ("qualifications", "education", "minimum qualifications")


def parse_job_description(jd_text: str) -> JobDescriptionData:
    """Extract required skills, preferred skills, and qualifications from a job description."""
    required_lines: list[str] = []
    preferred_lines: list[str] = []
    qualification_lines: list[str] = []

    current_bucket = "required"
    for raw_line in jd_text.splitlines():
        line = raw_line.strip()
        if not line:
            continue

        normalized = re.sub(r"[:\-_]+$", "", line).strip().lower()
        if any(h in normalized for h in JD_PREFERRED_HEADERS):
            current_bucket = "preferred"
            continue
        if any(h in normalized for h in JD_QUALIFICATION_HEADERS):
            current_bucket = "qualifications"
            continue
        if any(h in normalized for h in JD_REQUIRED_HEADERS):
            current_bucket = "required"
            continue

        if current_bucket == "preferred":
            preferred_lines.append(line)
        elif current_bucket == "qualifications":
            qualification_lines.append(line)
        else:
            required_lines.append(line)

    required_skills = extract_skills_deterministic("\n".join(required_lines))
    preferred_skills = [
        s for s in extract_skills_deterministic("\n".join(preferred_lines)) if s not in required_skills
    ]

    if not required_skills and not preferred_skills:
        required_skills = extract_skills_deterministic(jd_text)

    return JobDescriptionData(
        required_skills=required_skills,
        preferred_skills=preferred_skills,
        qualifications=qualification_lines,
    )
