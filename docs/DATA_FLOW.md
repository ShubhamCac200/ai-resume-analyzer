# Data Flow

```mermaid
sequenceDiagram
    participant U as User (Browser)
    participant N as Next.js (api.ts)
    participant F as Flask (/api/analyze)
    participant P as pdf_service + parser_service
    participant M as matcher_service
    participant AI as ai_service (Groq/OpenAI)

    U->>N: Select PDF + Paste JD + Check Consent
    N->>F: POST multipart/form-data
    F->>P: Validate PDF & Extract Text
    P-->>F: Raw Text -> ResumeData + JobDescriptionData
    F->>M: calculate_match(resume, jd)
    M-->>F: MatchResult (0-100 score)
    F->>AI: generate_resume_suggestions(...)
    AI-->>F: Validated AISuggestions
    F-->>N: 200 JSON Response
    N-->>U: Render ResultsDashboard
```
