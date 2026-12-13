# AI Resume Analyzer

A learning-first full-stack AI application that lets you upload a PDF resume, compare it against a job description using **deterministic Python matching**, and receive **grounded AI improvement suggestions** via an OpenAI-compatible API (such as Groq or OpenAI).

## Tech Stack
- **Frontend**: Next.js (App Router), TypeScript, Tailwind CSS
- **Backend**: Python, Flask, Flask-CORS, Pydantic, `pypdf`, `openai`
- **Testing**: Pytest (17 backend tests), TypeScript (`tsc --noEmit`)

## Quick Start

### 1. Backend
```powershell
cd backend
python -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
# Edit .env with your Groq/OpenAI API key
python app.py
```
Backend runs on `http://localhost:5000`.

### 2. Frontend
```powershell
cd frontend
npm install
npm run dev
```
Frontend runs on `http://localhost:3000`.

## Documentation
See the `docs/` folder for detailed, beginner-friendly guides:
- [ARCHITECTURE.md](docs/ARCHITECTURE.md)
- [PROJECT_STRUCTURE.md](docs/PROJECT_STRUCTURE.md)
- [API_DOCUMENTATION.md](docs/API_DOCUMENTATION.md)
- [DATA_FLOW.md](docs/DATA_FLOW.md)
- [FLASK_FILE_UPLOAD_GUIDE.md](docs/FLASK_FILE_UPLOAD_GUIDE.md)
- [PDF_PROCESSING.md](docs/PDF_PROCESSING.md)
- [RESUME_PARSING.md](docs/RESUME_PARSING.md)
- [MATCHING_ALGORITHM.md](docs/MATCHING_ALGORITHM.md)
- [AI_INTEGRATION.md](docs/AI_INTEGRATION.md)
- [NEXTJS_CONCEPTS.md](docs/NEXTJS_CONCEPTS.md)
- [TESTING.md](docs/TESTING.md)
- [DEBUGGING.md](docs/DEBUGGING.md)
- [LEARNINGS.md](docs/LEARNINGS.md)
