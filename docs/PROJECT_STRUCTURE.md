# Project Structure

```text
ai-resume-analyzer/
├── README.md
├── docs/                       # Learning & architecture documentation
├── backend/
│   ├── app.py                  # Flask app factory & error handlers
│   ├── config.py               # Environment config & upload limits
│   ├── requirements.txt        # Pinned Python dependencies
│   ├── .env.example            # Template for API keys & settings
│   ├── routes/
│   │   ├── health.py           # GET /api/health
│   │   └── resume.py           # /api/upload-pdf, /api/extract-text, /api/analyze
│   ├── services/
│   │   ├── pdf_service.py      # PDF validation, temp files, pypdf extraction
│   │   ├── parser_service.py   # Resume & JD deterministic parsing
│   │   ├── matcher_service.py  # Weighted deterministic skill matching
│   │   └── ai_service.py       # OpenAI-compatible LLM + Pydantic validation
│   ├── schemas/
│   │   └── models.py           # Pydantic models
│   └── tests/                  # Pytest suite (17 tests)
└── frontend/
    └── src/
        ├── app/page.tsx        # Main page & React state
        ├── components/         # UploadForm.tsx, ResultsDashboard.tsx
        ├── lib/api.ts          # fetch + FormData wrapper
        └── types/resume.ts     # TypeScript interfaces
```
