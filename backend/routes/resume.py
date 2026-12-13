import os
from flask import Blueprint, jsonify, request

from services.ai_service import AIServiceError, generate_resume_suggestions
from services.matcher_service import calculate_match
from services.parser_service import parse_job_description, parse_resume_text
from services.pdf_service import (
    PDFExtractionError,
    PDFValidationError,
    extract_text_from_pdf,
    save_temp_pdf,
    validate_pdf_upload,
)

resume_bp = Blueprint("resume", __name__, url_prefix="/api")


@resume_bp.post("/upload-pdf")
def upload_pdf():
    """Validate an uploaded PDF resume via multipart/form-data."""
    if "resume" not in request.files:
        return jsonify({"error": "Missing 'resume' field in form-data."}), 400

    file_storage = request.files["resume"]

    try:
        safe_name, size_bytes = validate_pdf_upload(file_storage)
    except PDFValidationError as exc:
        return jsonify({"error": str(exc)}), 400

    temp_path = None
    try:
        temp_path = save_temp_pdf(file_storage)
        return (
            jsonify(
                {
                    "message": "PDF uploaded and validated successfully.",
                    "filename": safe_name,
                    "size_bytes": size_bytes,
                }
            ),
            200,
        )
    finally:
        if temp_path and os.path.exists(temp_path):
            os.remove(temp_path)


@resume_bp.post("/extract-text")
def extract_pdf_text():
    """Validate an uploaded PDF and extract its text."""
    if "resume" not in request.files:
        return jsonify({"error": "Missing 'resume' field in form-data."}), 400

    file_storage = request.files["resume"]

    try:
        safe_name, _ = validate_pdf_upload(file_storage)
    except PDFValidationError as exc:
        return jsonify({"error": str(exc)}), 400

    temp_path = None
    try:
        temp_path = save_temp_pdf(file_storage)
        text, page_count = extract_text_from_pdf(temp_path)
        return (
            jsonify(
                {
                    "filename": safe_name,
                    "page_count": page_count,
                    "character_count": len(text),
                    "text": text,
                }
            ),
            200,
        )
    except PDFExtractionError as exc:
        return jsonify({"error": str(exc)}), 422
    finally:
        if temp_path and os.path.exists(temp_path):
            os.remove(temp_path)


@resume_bp.post("/analyze")
def analyze_resume():
    """Full pipeline: validate PDF, extract text, parse, match deterministically, and get AI suggestions."""
    if "resume" not in request.files:
        return jsonify({"error": "Missing 'resume' field in form-data."}), 400

    jd_text = (request.form.get("job_description") or "").strip()
    if not jd_text:
        return jsonify({"error": "Job description is required."}), 400

    consent = (request.form.get("consent") or "").strip().lower()
    if consent not in {"true", "1", "yes"}:
        return (
            jsonify(
                {
                    "error": "User consent is required before sending resume data to an external AI service."
                }
            ),
            400,
        )

    file_storage = request.files["resume"]
    try:
        safe_name, _ = validate_pdf_upload(file_storage)
    except PDFValidationError as exc:
        return jsonify({"error": str(exc)}), 400

    temp_path = None
    try:
        temp_path = save_temp_pdf(file_storage)
        raw_text, page_count = extract_text_from_pdf(temp_path)
    except PDFExtractionError as exc:
        return jsonify({"error": str(exc)}), 422
    finally:
        if temp_path and os.path.exists(temp_path):
            os.remove(temp_path)

    resume_data = parse_resume_text(raw_text)
    jd_data = parse_job_description(jd_text)
    match_result = calculate_match(resume_data, jd_data)

    try:
        ai_suggestions = generate_resume_suggestions(resume_data, jd_data, match_result)
    except AIServiceError as exc:
        return jsonify({"error": str(exc)}), 502

    return (
        jsonify(
            {
                "filename": safe_name,
                "page_count": page_count,
                "resume_data": resume_data.model_dump(),
                "job_data": jd_data.model_dump(),
                "match_result": match_result.model_dump(),
                "ai_suggestions": ai_suggestions.model_dump(),
            }
        ),
        200,
    )
