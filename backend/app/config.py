"""
Configuration settings for InsightForge AI backend.
"""

import os
from typing import Optional

# Application settings
APP_NAME = "InsightForge AI"
APP_VERSION = "0.1.0"

# Database
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./insightforge.db")

# CORS settings
CORS_ORIGINS = [
    "http://localhost:3000",
    "http://localhost:5173",
]

# File upload settings
UPLOAD_DIR = "uploads"
MAX_UPLOAD_SIZE = 20 * 1024 * 1024  # 20 MB

# Gemini AI settings
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-2.0-flash")

# API settings
API_PREFIX = "/api"
