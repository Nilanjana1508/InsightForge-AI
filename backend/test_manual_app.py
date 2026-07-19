#!/usr/bin/env python
"""Test if the issue is with how the app is being imported."""

import sys
sys.path.insert(0, '.')

print("Creating a fresh app instance with manual router registration...")

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.config import APP_NAME, APP_VERSION, CORS_ORIGINS
from app.api.routes import session, upload, analysis, chat, report, dashboard
from app.database import create_tables
from app.models import AnalysisSession, UploadedDocument

# Create app manually
test_app = FastAPI(
    title=APP_NAME,
    version=APP_VERSION,
    description="Backend API for InsightForge AI Test",
)

# Add CORS middleware
test_app.add_middleware(
    CORSMiddleware,
    allow_origins=CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
print("Including routers...")
test_app.include_router(session.router, prefix="/session", tags=["session"])
print(f"  After session: {len([r for r in test_app.routes if hasattr(r, 'methods')])} routes")

test_app.include_router(upload.router, prefix="/upload", tags=["upload"])
print(f"  After upload: {len([r for r in test_app.routes if hasattr(r, 'methods')])} routes")

test_app.include_router(analysis.router, prefix="/analysis", tags=["analysis"])
print(f"  After analysis: {len([r for r in test_app.routes if hasattr(r, 'methods')])} routes")

test_app.include_router(chat.router, prefix="/chat", tags=["chat"])
print(f"  After chat: {len([r for r in test_app.routes if hasattr(r, 'methods')])} routes")

test_app.include_router(report.router, prefix="/report", tags=["report"])
print(f"  After report: {len([r for r in test_app.routes if hasattr(r, 'methods')])} routes")

test_app.include_router(dashboard.router, prefix="/dashboard", tags=["dashboard"])
print(f"  After dashboard: {len([r for r in test_app.routes if hasattr(r, 'methods')])} routes")

# Add root and health endpoints
@test_app.get("/")
async def root():
    """Root endpoint."""
    return {
        "message": f"Welcome to {APP_NAME} API",
        "version": APP_VERSION,
    }

@test_app.get("/health")
async def health():
    """Health check endpoint."""
    return {"status": "healthy"}

print(f"\nFinal route count: {len([r for r in test_app.routes if hasattr(r, 'methods')])} routes")

# List all routes
from fastapi.routing import APIRoute
api_routes = [r for r in test_app.routes if isinstance(r, APIRoute)]
print(f"\nAll routes ({len(api_routes)}):")
for route in sorted(api_routes, key=lambda r: r.path):
    methods = ', '.join(sorted(route.methods)) if route.methods else 'N/A'
    print(f"  {route.path:50} {methods}")
