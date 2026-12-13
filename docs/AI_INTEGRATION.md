# AI Integration

`ai_service.py` uses the `openai` Python SDK configured via `.env`:
- `OPENAI_API_KEY`
- `OPENAI_BASE_URL` (e.g., `https://api.groq.com/openai/v1` for Groq)
- `OPENAI_MODEL` (e.g., `llama-3.3-70b-versatile`)

## Guardrails
1. **Consent**: `/api/analyze` rejects requests unless `consent=true`.
2. **No Fabrication**: The system prompt forbids inventing skills or experience.
3. **Pydantic Validation**: `AISuggestions.model_validate_json()` enforces the exact JSON schema; invalid responses raise `AIServiceError` (`502`).
