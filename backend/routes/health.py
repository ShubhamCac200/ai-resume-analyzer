from flask import Blueprint, jsonify

health_bp = Blueprint("health", __name__, url_prefix="/api")


@health_bp.get("/health")
def health_check():
    """Return a simple JSON payload confirming the backend is running."""
    return jsonify({"status": "ok", "service": "ai-resume-analyzer-backend"}), 200
