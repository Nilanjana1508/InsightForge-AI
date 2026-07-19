"""
Google Gemini API client service.

Provides a reusable interface for interacting with Google's Gemini AI models.
"""

import os
import traceback
from typing import Optional
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


class GeminiClientError(Exception):
    """Base exception for Gemini client errors."""
    pass


class GeminiConfigurationError(GeminiClientError):
    """Raised when Gemini client is not properly configured."""
    pass


class GeminiAPIError(GeminiClientError):
    """Raised when Gemini API request fails."""
    pass


class GeminiClient:
    """
    Reusable client for interacting with Google Gemini API.

    Manages API initialization, model selection, and request handling.
    Implements singleton pattern for efficient resource usage.
    """

    _instance: Optional["GeminiClient"] = None

    def __init__(self, api_key: Optional[str] = None, model: Optional[str] = None):
        """
        Initialize Gemini client.
        """

        if api_key is None:
            api_key = os.getenv("GEMINI_API_KEY")

        if model is None:
            model = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")

        if not api_key or not isinstance(api_key, str) or api_key.strip() == "":
            raise GeminiConfigurationError(
                "GEMINI_API_KEY is required and must be a non-empty string."
            )

        if not model or not isinstance(model, str) or model.strip() == "":
            raise GeminiConfigurationError(
                "GEMINI_MODEL must be a non-empty string."
            )

        self.api_key = api_key.strip()
        self.model = model.strip()
        self.client = None

        self._initialize_client()

    def _initialize_client(self):
        """Initialize the Gemini client."""

        try:
            import google.generativeai as genai
        except ImportError:
            raise GeminiConfigurationError(
                "google-generativeai library is not installed."
            )

        try:
            genai.configure(api_key=self.api_key)
            self.client = genai.GenerativeModel(self.model)

            print("=" * 80)
            print("Gemini client initialized")
            print("Model :", self.model)
            print("API Key Prefix :", self.api_key[:10] + "...")
            print("=" * 80)

        except Exception as e:
            traceback.print_exc()
            raise GeminiConfigurationError(
                f"Failed to initialize Gemini client: {e}"
            )

    def generate(self, prompt: str) -> str:
        """
        Generate text using Gemini API.
        """

        if not prompt or not isinstance(prompt, str):
            raise ValueError("Prompt must be a non-empty string")

        if not self.client:
            raise GeminiConfigurationError(
                "Gemini client is not initialized."
            )

        try:
            print("\n" + "=" * 80)
            print("SENDING REQUEST TO GEMINI")
            print("=" * 80)
            print("Model:", self.model)
            print("Prompt Length:", len(prompt), "characters")
            print("\nPrompt Preview:\n")
            print(prompt[:500])

            if len(prompt) > 500:
                print("\n... Prompt truncated ...")

            print("=" * 80)

            response = self.client.generate_content(
                prompt,
                generation_config={
                    "temperature": 0.2,
                    "max_output_tokens": 4096,
                },
            )

            print("\nGemini request completed successfully.")

            if response is None:
                raise GeminiAPIError("Gemini returned None.")

            if not hasattr(response, "text"):
                print(response)
                raise GeminiAPIError(
                    "Gemini response has no text attribute."
                )

            if not response.text:
                print(response)
                raise GeminiAPIError(
                    "Gemini returned empty text."
                )

            return response.text

        except Exception as e:
            print("\n" + "=" * 80)
            print("FULL GEMINI EXCEPTION")
            print("=" * 80)
            print("Exception Type:")
            print(type(e))
            print("\nException:")
            print(repr(e))
            print("\nMessage:")
            print(str(e))
            print("\nTraceback:")
            traceback.print_exc()
            print("=" * 80)

            # Raise the ORIGINAL exception.
            # This helps us see Google's exact error.
            raise

    @classmethod
    def get_instance(
        cls,
        api_key: Optional[str] = None,
        model: Optional[str] = None,
    ) -> "GeminiClient":

        if cls._instance is None:
            cls._instance = cls(
                api_key=api_key,
                model=model,
            )

        return cls._instance

    @classmethod
    def reset_instance(cls):
        """Reset singleton instance."""
        cls._instance = None