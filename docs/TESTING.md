# Testing

## Backend (Pytest)
Run all 17 unit and integration tests:
```powershell
cd backend
.\venv\Scripts\python.exe -m pytest -v
```
Covers: health check, PDF upload validation, `pypdf` extraction (including scanned/corrupted PDFs), resume & JD parsing, deterministic matching, and `/api/analyze` (with mocked LLM).

## Frontend (TypeScript)
```powershell
cd frontend
npx tsc --noEmit
```
