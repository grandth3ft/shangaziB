"""
Production WSGI Entry Point
----------------------------
Used by Gunicorn in production on Render.

Start command (set in render.yaml):
    gunicorn wsgi:app --workers 2 --bind 0.0.0.0:$PORT --timeout 120 --preload

--preload: loads app once before forking workers — catches startup errors early
           and prints them to Render logs before any request is made.
"""

import os
import sys
from dotenv import load_dotenv

load_dotenv()

# ── Early startup logging ─────────────────────────────────────────────────
# Print to stderr so Render captures it even before the logger is set up.
print("[wsgi] Starting Shangazi backend (production)...", flush=True)
print(f"[wsgi] Python {sys.version}", flush=True)
print(f"[wsgi] DATABASE_URL set: {bool(os.environ.get('DATABASE_URL'))}", flush=True)
print(f"[wsgi] JWT_SECRET_KEY set: {bool(os.environ.get('JWT_SECRET_KEY'))}", flush=True)
print(f"[wsgi] FRONTEND_URL: {os.environ.get('FRONTEND_URL', 'NOT SET')}", flush=True)

try:
    from app import create_app
    app = create_app(config_name="production")
    print("[wsgi] App created successfully.", flush=True)
except Exception as e:
    print(f"[wsgi] FATAL: App creation failed: {e}", file=sys.stderr, flush=True)
    import traceback
    traceback.print_exc()
    # Re-raise so Gunicorn exits with an error (visible in Render logs)
    raise
