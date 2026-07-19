"""
Google Gemini API client service.
Uses the new google-genai SDK.
"""


import os
import traceback
from typing import Optional

from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()


class GeminiClientError(Exception):
    pass


class GeminiConfigurationError(GeminiClientError):
    pass


class GeminiAPIError(GeminiClientError):
    pass


class GeminiClient:

    _instance: Optional["GeminiClient"] = None

    def __init__(self, api_key: Optional[str] = None, model: Optional[str] = None):

        if api_key is None:
            api_key = os.getenv("GEMINI_API_KEY")

        if model is None:
            model = os.getenv("GEMINI_MODEL", "gemini-2.0-flash")



        if not api_key:
            raise GeminiConfigurationError("GEMINI_API_KEY not found.")

        self.api_key = api_key.strip()
        self.model = model.strip()

        self.client = genai.Client(api_key=self.api_key)

        print("=" * 80)
        print("Gemini client initialized")
        print("Model :", self.model)
        print("API Key Prefix :", self.api_key[:10] + "...")
        print("=" * 80)

    def generate(self, prompt: str) -> str:

        if not prompt:
            raise ValueError("Prompt cannot be empty.")

        # List of fallback models if the configured one is unavailable
        models_to_try = [self.model]
        
        # Add fallback models
        if self.model != "gemini-2.0-flash":
            models_to_try.append("gemini-2.0-flash")
        if self.model != "gemini-2.0-flash-lite":
            models_to_try.append("gemini-2.0-flash-lite")
        
        last_error = None
        errors_by_model = {}
        
        for model_to_try in models_to_try:
            try:
                print("\n" + "=" * 80)
                print("SENDING REQUEST TO GEMINI")
                print("=" * 80)
                print("Model:", model_to_try)
                print("Prompt Length:", len(prompt))

                response = self.client.models.generate_content(
                    model=model_to_try,
                    contents=prompt,
                    config=types.GenerateContentConfig(
                        temperature=0.2,
                        max_output_tokens=4096,
                    ),
                )

                if not response.text:
                    raise GeminiAPIError("Gemini returned empty text.")

                return response.text

            except Exception as e:
                last_error = e
                error_msg = str(e)
                errors_by_model[model_to_try] = error_msg
                
                print(f"\n[ERROR] Model '{model_to_try}' failed: {error_msg[:100]}...")
                
                # If it's a 404 model not found, try the next model
                if "404" in error_msg.lower() and "not found" in error_msg.lower():
                    print(f"[INFO] Model '{model_to_try}' not available, trying next fallback...")
                    continue
                
                # For other errors (like auth errors), don't retry - handle them below
                break
        
        # If we exhausted all models or got a non-404 error, handle it
        print("\n" + "=" * 80)
        print("FULL GEMINI EXCEPTION")
        print("=" * 80)
        traceback.print_exc()

        msg = str(last_error).lower() if last_error else ""

        if "429" in msg or "quota" in msg:
            raise GeminiAPIError(
                "API quota exceeded."
            ) from last_error

        if "401" in msg or "403" in msg or "unauthorized" in msg or "forbidden" in msg:
            error_details = "\n".join(f"  {m}: {e[:80]}" for m, e in errors_by_model.items())
            raise GeminiConfigurationError(
                f"Invalid or unauthorized Gemini API key:\n{error_details}"
            ) from last_error

        if "404" in msg or "not found" in msg:
            error_details = "\n".join(f"  {m}: {e[:80]}" for m, e in errors_by_model.items())
            raise GeminiConfigurationError(
                f"No available Gemini models. Tried: {', '.join(models_to_try)}\nErrors:\n{error_details}"
            ) from last_error

        raise GeminiAPIError(str(last_error)) from last_error




    @classmethod
    def get_instance(cls, api_key=None, model=None):

        if cls._instance is None:
            cls._instance = cls(api_key, model)

        return cls._instance

    @classmethod
    def reset_instance(cls):
        cls._instance = None