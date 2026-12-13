# Debugging Guide

- **CORS Errors**: Ensure `CORS_ORIGINS=http://localhost:3000` in `backend/.env` matches your Next.js URL.
- **`413 File Too Large`**: Increase `MAX_CONTENT_LENGTH` in `backend/.env` if needed.
- **`422 Scanned PDF`**: The PDF has no selectable text; test with a digital PDF exported from Word/Google Docs/LaTeX.
- **`502 LLM API Error`**: Check `OPENAI_API_KEY`, `OPENAI_BASE_URL`, and `OPENAI_MODEL` in `backend/.env`.
