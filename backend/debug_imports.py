#!/usr/bin/env python
"""Debug script to trace imports."""

import sys
import traceback

print("Step 1: Import FastAPI...")
from fastapi import FastAPI
print("  OK")

print("Step 2: Import database...")
from app.database import Base, engine, SessionLocal
print("  OK")

print("Step 3: Import models...")
from app.models.session import AnalysisSession
from app.models.document import UploadedDocument
print("  OK - Models imported")

print("Step 4: Import config...")
from app.config import APP_NAME, APP_VERSION, CORS_ORIGINS
print("  OK")

print("Step 5: Import routes one by one...")
try:
    print("  - Importing session routes...")
    from app.api.routes import session
    print("    OK")
except Exception as e:
    print(f"    ERROR: {e}")
    traceback.print_exc()

try:
    print("  - Importing upload routes...")
    from app.api.routes import upload
    print("    OK")
except Exception as e:
    print(f"    ERROR: {e}")
    traceback.print_exc()

try:
    print("  - Importing analysis routes...")
    from app.api.routes import analysis
    print("    OK")
except Exception as e:
    print(f"    ERROR: {e}")
    traceback.print_exc()

try:
    print("  - Importing chat routes...")
    from app.api.routes import chat
    print("    OK")
except Exception as e:
    print(f"    ERROR: {e}")
    traceback.print_exc()

try:
    print("  - Importing report routes...")
    from app.api.routes import report
    print("    OK")
except Exception as e:
    print(f"    ERROR: {e}")
    traceback.print_exc()

try:
    print("  - Importing dashboard routes...")
    from app.api.routes import dashboard
    print("    OK")
except Exception as e:
    print(f"    ERROR: {e}")
    traceback.print_exc()

print("\nStep 6: Create FastAPI app...")
app = FastAPI(title=APP_NAME, version=APP_VERSION)
print("  OK")

print("\nStep 7: Register routers...")
from fastapi.middleware.cors import CORSMiddleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

try:
    print("  - Including session router...")
    from app.api.routes import session
    app.include_router(session.router, prefix="/session", tags=["session"])
    print("    OK")
except Exception as e:
    print(f"    ERROR: {e}")
    traceback.print_exc()

try:
    print("  - Including upload router...")
    from app.api.routes import upload
    app.include_router(upload.router, prefix="/upload", tags=["upload"])
    print("    OK")
except Exception as e:
    print(f"    ERROR: {e}")
    traceback.print_exc()

try:
    print("  - Including analysis router...")
    from app.api.routes import analysis
    app.include_router(analysis.router, prefix="/analysis", tags=["analysis"])
    print("    OK")
except Exception as e:
    print(f"    ERROR: {e}")
    traceback.print_exc()

try:
    print("  - Including chat router...")
    from app.api.routes import chat
    app.include_router(chat.router, prefix="/chat", tags=["chat"])
    print("    OK")
except Exception as e:
    print(f"    ERROR: {e}")
    traceback.print_exc()

try:
    print("  - Including report router...")
    from app.api.routes import report
    app.include_router(report.router, prefix="/report", tags=["report"])
    print("    OK")
except Exception as e:
    print(f"    ERROR: {e}")
    traceback.print_exc()

try:
    print("  - Including dashboard router...")
    from app.api.routes import dashboard
    app.include_router(dashboard.router, prefix="/dashboard", tags=["dashboard"])
    print("    OK")
except Exception as e:
    print(f"    ERROR: {e}")
    traceback.print_exc()

print("\nStep 8: List routes...")
from fastapi.routing import APIRoute
api_routes = [r for r in app.routes if isinstance(r, APIRoute)]
print(f"Total API routes: {len(api_routes)}")
for route in api_routes:
    if route.path not in ["/openapi.json", "/docs", "/docs/oauth2-redirect", "/redoc"]:
        methods = ", ".join(route.methods) if route.methods else "N/A"
        print(f"  {route.path:40} [{methods}]")

print("\n[SUCCESS] Backend structure is valid!")
