# Resume Parsing

`parser_service.py` extracts structured `ResumeData` deterministically:
- **Email & Phone**: Regular expressions (`EMAIL_REGEX`, `PHONE_REGEX`).
- **Skills**: Case-insensitive word-boundary matching (`(?<!\w)skill(?!\w)`) against `KNOWN_SKILLS`.
- **Name**: Top-line heuristic skipping emails and numbers.
- **Sections**: Splits lines under `Education`, `Work Experience`, and `Projects` headers.
