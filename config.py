import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Uploads directory (relative to project)
UPLOAD_FOLDER = os.path.join(BASE_DIR, "uploads")

# Prefer an environment-provided DATABASE_URL (e.g. for production).
# For local development/default, fall back to a simple SQLite DB file.
# If you really want PostgreSQL, set the environment variable
# DATABASE_URL appropriately (ensure special characters in the
# password are URL-encoded).
DATABASE_URL = os.environ.get("DATABASE_URL") or f"sqlite:///{os.path.join(BASE_DIR, 'resume.db')}"
