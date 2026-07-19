#!/usr/bin/env python3
import sys
import os
os.chdir('backend')
sys.path.insert(0, '.')

try:
    from app.api.routes import chat
    print("Chat imports OK")
except Exception as e:
    print(f"ERROR: {e}")
    exit(1)

try:
    from app.api.routes import report
    print("Report imports OK")
except Exception as e:
    print(f"ERROR: {e}")
    exit(1)

try:
    from app.services import response_cache
    print("Response cache imports OK")
except Exception as e:
    print(f"ERROR: {e}")
    exit(1)

print("\nAll imports successful!")
