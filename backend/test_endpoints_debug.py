#!/usr/bin/env python
"""Test the chat and report endpoints by running them directly."""
import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

from app.database import SessionLocal
from app.models.session import AnalysisSession
import json

db = SessionLocal()

# Check sessions
sessions = db.query(AnalysisSession).all()
print(f"Total sessions: {len(sessions)}")

if sessions:
    for session in sessions[:3]:
        print(f"\nSession {session.id}:")
        print(f"  - has_analysis_result: {bool(session.analysis_result)}")
        if session.analysis_result:
            try:
                analysis = json.loads(session.analysis_result)
                print(f"  - analysis keys: {list(analysis.keys())}")
            except:
                print(f"  - analysis is not valid JSON")
else:
    print("No sessions found. Need to seed data first.")

# Now let's try importing the GeminiClient to check for API errors
print("\n" + "="*80)
print("Testing Gemini Client Import")
print("="*80)
try:
    from app.services.gemini_client import GeminiClient, GeminiAPIError, GeminiConfigurationError
    print("✓ GeminiClient imported successfully")
    
    # Try to instantiate it
    try:
        client = GeminiClient.get_instance()
        print(f"✓ GeminiClient instantiated with model: {client.model}")
    except GeminiConfigurationError as e:
        print(f"✗ GeminiConfigurationError: {e}")
    except Exception as e:
        print(f"✗ Unexpected error: {type(e).__name__}: {e}")
        import traceback
        traceback.print_exc()
        
except Exception as e:
    print(f"✗ Failed to import GeminiClient: {e}")
    import traceback
    traceback.print_exc()

db.close()
