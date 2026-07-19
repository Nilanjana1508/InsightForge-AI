#!/usr/bin/env python3
"""
Direct function call test - bypasses HTTP to see real Python exceptions.
Calls the chat and report handler functions directly.
"""

import sys
import os
import traceback
import json
import asyncio

# Add backend to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__)))

print("=" * 100)
print("DIRECT FUNCTION CALL TEST")
print("=" * 100)

# Step 1: Import the database setup
print("\n[1] Setting up database connection...")
try:
    from app.database import SessionLocal, engine, Base
    from app.models.session import AnalysisSession
    print("[OK] Database imports successful")
except Exception as e:
    print(f"[FAIL] Database import failed: {e}")
    traceback.print_exc()
    sys.exit(1)

# Step 2: Import route handlers
print("\n[2] Importing route handlers...")
try:
    from app.api.routes.chat import chat_with_analysis, ChatRequest
    from app.api.routes.report import generate_report
    print("[OK] Route handlers imported")
except Exception as e:
    print(f"[FAIL] Route import failed: {e}")
    traceback.print_exc()
    sys.exit(1)

# Step 3: Get a database session
print("\n[3] Creating database session...")
try:
    db = SessionLocal()
    print("[OK] Database session created")
except Exception as e:
    print(f"[FAIL] Database session creation failed: {e}")
    traceback.print_exc()
    sys.exit(1)

# Step 4: Find a session with analysis results
print("\n[4] Querying for sessions with analysis results...")
try:
    sessions = db.query(AnalysisSession).filter(
        AnalysisSession.analysis_result.isnot(None)
    ).all()
    print(f"[OK] Found {len(sessions)} sessions with analysis results")
    
    if not sessions:
        print("[WARN] No sessions with analysis results found. Showing available sessions:")
        all_sessions = db.query(AnalysisSession).limit(5).all()
        for s in all_sessions:
            print(f"  - ID: {s.id}, Project: {s.project_name}, Status: {s.status}, Has Analysis: {bool(s.analysis_result)}")
        print("\n[WARN] Please run the upload and analysis flow first to create a session with results")
        sys.exit(0)
    
    session = sessions[0]
    session_id = session.id
    print(f"[OK] Using session ID: {session_id}")
    print(f"  Project: {session.project_name}")
    print(f"  Status: {session.status}")
    print(f"  Analysis result preview: {session.analysis_result[:100]}...")
    
except Exception as e:
    print(f"[FAIL] Session query failed: {e}")
    traceback.print_exc()
    sys.exit(1)

# Async test functions
async def test_chat():
    print("\n" + "=" * 100)
    print("TESTING CHAT ENDPOINT")
    print("=" * 100)
    
    try:
        print(f"\nCalling chat_with_analysis(session_id={session_id}, request=ChatRequest(question='What are the main themes?'), db=db)...")
        
        request = ChatRequest(question="What are the main themes?")
        response = await chat_with_analysis(session_id=session_id, request=request, db=db)
        
        print(f"\n[OK] CHAT SUCCESS!")
        print(f"  Answer: {response.answer[:200]}...")
        
    except Exception as e:
        print(f"\n[FAIL] CHAT FAILED!")
        print(f"  Exception type: {type(e).__name__}")
        print(f"  Exception message: {str(e)}")
        print(f"\n  Full traceback:")
        traceback.print_exc()

async def test_report():
    print("\n" + "=" * 100)
    print("TESTING REPORT ENDPOINT")
    print("=" * 100)
    
    try:
        print(f"\nCalling generate_report(session_id={session_id}, db=db)...")
        
        response = await generate_report(session_id=session_id, db=db)
        
        print(f"\n[OK] REPORT SUCCESS!")
        print(f"  Report: {response.report[:200]}...")
        
    except Exception as e:
        print(f"\n[FAIL] REPORT FAILED!")
        print(f"  Exception type: {type(e).__name__}")
        print(f"  Exception message: {str(e)}")
        print(f"\n  Full traceback:")
        traceback.print_exc()

# Step 5 & 6: Run async tests
async def main():
    await test_chat()
    await test_report()

asyncio.run(main())

# Cleanup
print("\n[7] Cleaning up...")
db.close()
print("[OK] Done")
