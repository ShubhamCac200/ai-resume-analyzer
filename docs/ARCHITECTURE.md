# Architecture

The application uses a **decoupled client-server architecture** with a strict separation between deterministic logic and LLM-generated feedback.

```mermaid
flowchart LR
    UI["Next.js Frontend (localhost:3000)"] -->|"POST /api/analyze (multipart/form-data)"| API["Flask Backend (localhost:5000)"]
    API --> PDF["pdf_service.py (pypdf)"]
    PDF --> PARSER["parser_service.py (Regex + Heuristics)"]
    PARSER --> MATCHER["matcher_service.py (Deterministic Score)"]
    MATCHER --> AI["ai_service.py (OpenAI / Groq)"]
    AI --> API
    API -->|"Structured JSON"| UI
```

## Key Design Decisions
1. **No Database**: Resumes are processed in memory/temporary files and deleted immediately in a `finally` block.
2. **API Key Security**: Only the Flask backend talks to the LLM API.
3. **Deterministic Scoring**: The `0–100` match score is computed in Python, never by the LLM.
