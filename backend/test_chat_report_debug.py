#!/usr/bin/env python
"""
Comprehensive test script to identify exact errors in chat and report endpoints.
"""
import sys
import json
import traceback
from app.database import SessionLocal
from app.models.session import AnalysisSession
from app.services.prompt_builder import PromptBuilder
from app.services.gemini_client import GeminiClient, GeminiAPIError, GeminiConfigurationError

print("\n" + "="*80)
print("STEP 1: Checking database for sessions with analysis")
print("="*80)

db = SessionLocal()
sessions = db.query(AnalysisSession).all()
print(f"Total sessions in database: {len(sessions)}")

if not sessions:
    print("ERROR: No sessions found in database. Creating test session...")
    # Create a test session
    test_session = AnalysisSession(
        user_id=1,
        document_id=1,
        analysis_result=json.dumps({
            "summary": "Test analysis summary",
            "overall_sentiment": {
                "positive": 10,
                "neutral": 5,
                "negative": 2
            },
            "themes": ["Theme 1", "Theme 2"],
            "pain_points": ["Pain 1", "Pain 2"],
            "personas": ["Persona 1"],
            "feature_requests": ["Feature 1"],
            "recommendations": ["Recommendation 1"]
        })
    )
    db.add(test_session)
    db.commit()
    db.refresh(test_session)
    session_id = test_session.id
    print(f"[OK] Created test session with ID: {session_id}")
else:
    session_id = sessions[0].id
    print(f"[OK] Using existing session ID: {session_id}")

# Get the session
session = db.query(AnalysisSession).filter(AnalysisSession.id == session_id).first()

print("\n" + "="*80)
print("STEP 2: Verifying analysis_result")
print("="*80)

if not session.analysis_result:
    print("ERROR: Session has no analysis_result")
    sys.exit(1)

try:
    analysis = json.loads(session.analysis_result)
    print(f"[OK] Analysis parsed successfully")
    print(f"  - Keys: {list(analysis.keys())}")
except json.JSONDecodeError as e:
    print(f"ERROR: Failed to parse analysis_result: {e}")
    sys.exit(1)

print("\n" + "="*80)
print("STEP 3: Testing PromptBuilder")
print("="*80)

try:
    chat_prompt = PromptBuilder.build_chat_prompt("What are the main themes?", analysis)
    print(f"[OK] Chat prompt built successfully")
    print(f"  - Length: {len(chat_prompt)} characters")
except Exception as e:
    print(f"ERROR: Failed to build chat prompt: {e}")
    traceback.print_exc()
    sys.exit(1)

try:
    report_prompt = PromptBuilder.build_report_prompt(analysis)
    print(f"[OK] Report prompt built successfully")
    print(f"  - Length: {len(report_prompt)} characters")
except Exception as e:
    print(f"ERROR: Failed to build report prompt: {e}")
    traceback.print_exc()
    sys.exit(1)

print("\n" + "="*80)
print("STEP 4: Testing GeminiClient initialization")
print("="*80)

try:
    gemini_client = GeminiClient.get_instance()
    print(f"[OK] GeminiClient initialized")
    print(f"  - Model: {gemini_client.model}")
    print(f"  - API Key (prefix): {gemini_client.api_key[:10]}...")
except GeminiConfigurationError as e:
    print(f"ERROR (Configuration): {e}")
    sys.exit(1)
except Exception as e:
    print(f"ERROR: {type(e).__name__}: {e}")
    traceback.print_exc()
    sys.exit(1)

print("\n" + "="*80)
print("STEP 5: Testing chat prompt generation with Gemini")
print("="*80)

try:
    chat_answer = gemini_client.generate(chat_prompt)
    print(f"[OK] Chat generation successful")
    print(f"  - Response length: {len(chat_answer)} characters")
    print(f"  - Preview: {chat_answer[:100]}...")
except GeminiConfigurationError as e:
    print(f"ERROR (Configuration): {e}")
except GeminiAPIError as e:
    print(f"ERROR (API): {e}")
except Exception as e:
    print(f"ERROR: {type(e).__name__}: {e}")
    traceback.print_exc()
    sys.exit(1)

print("\n" + "="*80)
print("STEP 6: Testing report prompt generation with Gemini")
print("="*80)

try:
    report_text = gemini_client.generate(report_prompt)
    print(f"[OK] Report generation successful")
    print(f"  - Response length: {len(report_text)} characters")
    print(f"  - Preview: {report_text[:100]}...")
except GeminiConfigurationError as e:
    print(f"ERROR (Configuration): {e}")
except GeminiAPIError as e:
    print(f"ERROR (API): {e}")
except Exception as e:
    print(f"ERROR: {type(e).__name__}: {e}")
    traceback.print_exc()
    sys.exit(1)

print("\n" + "="*80)
print("ALL TESTS PASSED")
print("="*80)

db.close()
