# Key Learnings

1. **Multipart Uploads**: `FormData` + `request.files` + `secure_filename` + magic-byte checks (`%PDF-`) form a complete, secure upload pipeline.
2. **Deterministic vs. Probabilistic**: Keeping scoring in Python makes results reproducible and explainable, while reserving the LLM for qualitative coaching.
3. **Schema Validation**: Pydantic (`ResumeData`, `AISuggestions`) catches malformed LLM JSON before it reaches the frontend.
4. **Clean Resource Management**: Always delete temporary uploaded files in a `finally:` block.
