#!/usr/bin/env python
"""
Simpler test focusing on just error identification.
"""
import sys
import json
import traceback
import os

# Check API key
print("="*80)
print("CHECKING ENVIRONMENT")
print("="*80)
api_key = os.getenv("GEMINI_API_KEY")
if api_key:
    print(f"[OK] GEMINI_API_KEY is set: {api_key[:10]}...")
else:
    print("[ERROR] GEMINI_API_KEY is not set in environment")
    
model = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")
print(f"[OK] GEMINI_MODEL: {model}")

print("\n" + "="*80)
print("TESTING GEMINI CLIENT IMPORT AND INIT")
print("="*80)

try:
    from app.services.gemini_client import GeminiClient, GeminiAPIError, GeminiConfigurationError
    print("[OK] Imported GeminiClient")
    
    # Reset instance first
    GeminiClient.reset_instance()
    
    # Try to get instance
    try:
        client = GeminiClient.get_instance()
        print(f"[OK] GeminiClient initialized with model: {client.model}")
    except Exception as e:
        print(f"[ERROR] Failed to initialize GeminiClient:")
        print(f"  Type: {type(e).__name__}")
        print(f"  Message: {e}")
        print("\nFull traceback:")
        traceback.print_exc()
        sys.exit(1)
        
except ImportError as e:
    print(f"[ERROR] Failed to import GeminiClient: {e}")
    traceback.print_exc()
    sys.exit(1)

print("\n" + "="*80)
print("TESTING SIMPLE PROMPT")
print("="*80)

try:
    test_prompt = "Say hello in 5 words"
    print(f"Sending test prompt: {test_prompt}")
    response = client.generate(test_prompt)
    print(f"[OK] Got response: {response[:100]}")
except GeminiConfigurationError as e:
    print(f"[ERROR] Configuration error: {e}")
    sys.exit(1)
except GeminiAPIError as e:
    print(f"[ERROR] API error: {e}")
    # Check the original error
    if "429" in str(e).lower():
        print("  --> This is a quota/rate limit error")
    if "401" in str(e).lower():
        print("  --> This is an authentication error")
    if "invalid" in str(e).lower():
        print("  --> This is an invalid request error")
    sys.exit(1)
except Exception as e:
    print(f"[ERROR] Unexpected error: {type(e).__name__}: {e}")
    print("\nFull traceback:")
    traceback.print_exc()
    sys.exit(1)

print("\n" + "="*80)
print("ALL CHECKS PASSED")
print("="*80)
