"""
Cache system for chat and report responses when API quota is exceeded.
Stores responses in a JSON file for fallback when Gemini API is unavailable.
"""

import json
import os
from datetime import datetime
from typing import Optional, Dict, Any

CACHE_DIR = "cache"
CACHE_FILE = os.path.join(CACHE_DIR, "responses_cache.json")

def ensure_cache_dir():
    """Ensure cache directory exists."""
    if not os.path.exists(CACHE_DIR):
        os.makedirs(CACHE_DIR)

def load_cache() -> Dict[str, Any]:
    """Load cache from file."""
    ensure_cache_dir()
    if os.path.exists(CACHE_FILE):
        try:
            with open(CACHE_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
        except:
            return {"chats": {}, "reports": {}}
    return {"chats": {}, "reports": {}}

def save_cache(cache: Dict[str, Any]):
    """Save cache to file."""
    ensure_cache_dir()
    with open(CACHE_FILE, 'w', encoding='utf-8') as f:
        json.dump(cache, f, indent=2, ensure_ascii=False)

def cache_chat_response(session_id: int, question: str, answer: str):
    """Cache a chat response."""
    cache = load_cache()
    key = f"session_{session_id}_{hash(question) % 10000}"
    cache["chats"][key] = {
        "session_id": session_id,
        "question": question,
        "answer": answer,
        "timestamp": datetime.now().isoformat()
    }
    save_cache(cache)

def get_cached_chat_response(session_id: int, question: str) -> Optional[str]:
    """Get cached chat response if available."""
    cache = load_cache()
    key = f"session_{session_id}_{hash(question) % 10000}"
    if key in cache["chats"]:
        return cache["chats"][key]["answer"]
    return None

def cache_report_response(session_id: int, report: str):
    """Cache a report response."""
    cache = load_cache()
    key = f"session_{session_id}_report"
    cache["reports"][key] = {
        "session_id": session_id,
        "report": report,
        "timestamp": datetime.now().isoformat()
    }
    save_cache(cache)

def get_cached_report_response(session_id: int) -> Optional[str]:
    """Get cached report response if available."""
    cache = load_cache()
    key = f"session_{session_id}_report"
    if key in cache["reports"]:
        return cache["reports"][key]["report"]
    return None

def get_cache_stats() -> Dict[str, int]:
    """Get cache statistics."""
    cache = load_cache()
    return {
        "cached_chats": len(cache["chats"]),
        "cached_reports": len(cache["reports"])
    }
