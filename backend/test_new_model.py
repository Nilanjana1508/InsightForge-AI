#!/usr/bin/env python
import sys
import os

# Force the model to gemini-2.0-flash
os.environ['GEMINI_MODEL'] = 'gemini-2.0-flash'

from app.services.gemini_client import GeminiClient

print("Testing gemini-2.0-flash model...")

try:
    GeminiClient.reset_instance()
    client = GeminiClient.get_instance()
    print(f"[OK] Client initialized with model: {client.model}")
    
    print("Sending test prompt...")
    response = client.generate("Hello")
    print(f"[OK] Got response ({len(response)} chars): {response[:50]}...")
    
except Exception as e:
    print(f"[ERROR] {type(e).__name__}: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)
