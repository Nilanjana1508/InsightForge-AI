#!/usr/bin/env python3
import sys
import os
import asyncio

sys.path.insert(0, os.path.dirname(__file__))

from app.database import SessionLocal
from app.models.session import AnalysisSession
from app.api.routes.chat import chat_with_analysis, ChatRequest

db = SessionLocal()
session = db.query(AnalysisSession).filter(AnalysisSession.analysis_result.isnot(None)).first()

if not session:
    print("No session found")
    sys.exit(1)

async def test():
    try:
        req = ChatRequest(question="What are main themes?")
        resp = await chat_with_analysis(session.id, req, db)
        print("SUCCESS:")
        print(resp.answer)
    except Exception as e:
        print(f"ERROR: {type(e).__name__}: {e}")
        import traceback
        traceback.print_exc()
    finally:
        db.close()

asyncio.run(test())
