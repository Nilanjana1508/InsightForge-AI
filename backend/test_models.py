#!/usr/bin/env python
"""
Test with different model names to see which one works.
"""
import os
from app.services.gemini_client import GeminiClient

models_to_try = [
    "gemini-2.0-flash",
    "gemini-1.5-flash",
    "gemini-1.5-pro",
    "gemini-2.5-flash",
]

print("Testing different model names...")
print("="*80)

for model_name in models_to_try:
    print(f"\nTesting: {model_name}")
    print("-" * 40)
    
    # Reset singleton
    GeminiClient.reset_instance()
    
    try:
        client = GeminiClient(model=model_name)
        print(f"[OK] Initialized with {model_name}")
        
        # Try a simple test
        try:
            response = client.generate("Hi")
            print(f"[SUCCESS] {model_name} works!")
            print(f"  Response: {response[:50]}...")
            break
        except Exception as e:
            err_str = str(e).lower()
            if "404" in err_str or "not found" in err_str:
                print(f"[NOT FOUND] Model {model_name} not available")
            elif "429" in err_str or "quota" in err_str:
                print(f"[QUOTA] Model {model_name} has quota exceeded")
            elif "401" in err_str or "403" in err_str:
                print(f"[AUTH] Invalid API key")
            else:
                print(f"[ERROR] {type(e).__name__}: {e}")
    except Exception as e:
        print(f"[INIT ERROR] {type(e).__name__}: {e}")

print("\n" + "="*80)
print("Test complete")
