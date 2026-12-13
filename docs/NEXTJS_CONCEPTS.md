# Next.js Concepts

- **Client Components (`"use client"`)**: `UploadForm.tsx`, `ResultsDashboard.tsx`, and `page.tsx` use React hooks (`useState`) and browser APIs (`FormData`, `fetch`).
- **Sending a PDF to Flask**: `api.ts` appends the `File` to `new FormData()` and passes it to `fetch()` without setting `Content-Type` manually, allowing the browser to attach the `multipart/form-data` boundary.
- **TypeScript Contracts**: `src/types/resume.ts` mirrors the backend Pydantic models.
