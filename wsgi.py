"""PythonAnywhere WSGI entry point, shared by the web worker and Flask CLI."""
from pathlib import Path

from app import app as application

application.config.update(
    SESSION_COOKIE_SECURE=True,
    COINS_USE_WAL=False,
    DATA_DIR=Path(application.instance_path) / 'school-data',
)
