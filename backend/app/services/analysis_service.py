"""
Analysis service for coordinating document analysis workflow.

Integrates PromptBuilder and GeminiClient to analyze text documents
and return structured analysis results.
"""

import json
from typing import Dict, Any

from app.services.prompt_builder import PromptBuilder
from app.services.gemini_client import GeminiClient, GeminiAPIError, GeminiConfigurationError


class AnalysisServiceError(Exception):
    """Base exception for analysis service errors."""

    pass


class AnalysisValidationError(AnalysisServiceError):
    """Raised when input validation fails."""

    pass


class AnalysisParseError(AnalysisServiceError):
    """Raised when AI response cannot be parsed as JSON."""

    pass


class AnalysisService:
    """
    Service for analyzing text documents using Gemini AI.

    Coordinates prompt generation, API calls, and response parsing.
    """

    # Expected fields in analysis response
    REQUIRED_FIELDS = {
        "summary",
        "overall_sentiment",
        "themes",
        "pain_points",
        "personas",
        "feature_requests",
        "recommendations",
    }

    SENTIMENT_FIELDS = {"positive", "neutral", "negative"}

    @staticmethod
    def analyze_text(text: str) -> Dict[str, Any]:
        """
        Analyze text and return structured analysis results.

        Workflow:
        1. Validate input text
        2. Generate analysis prompt
        3. Send prompt to Gemini AI
        4. Parse returned JSON
        5. Validate response structure
        6. Return parsed dictionary

        Args:
            text: Document text to analyze

        Returns:
            Dictionary with analysis results containing:
            - summary: Brief summary of findings
            - overall_sentiment: Dict with positive/neutral/negative counts
            - themes: List of identified themes
            - pain_points: List of identified pain points
            - personas: List of identified user personas
            - feature_requests: List of requested features
            - recommendations: List of recommendations

        Raises:
            AnalysisValidationError: If input text is empty or invalid
            AnalysisParseError: If AI response is not valid JSON
            GeminiAPIError: If Gemini API request fails
            GeminiConfigurationError: If Gemini client is not configured
        """
        # Step 1: Validate input text
        AnalysisService._validate_input(text)

        # Step 2: Generate analysis prompt
        prompt = PromptBuilder.build_analysis_prompt(text)

        # Step 3: Send prompt to Gemini
        try:
            gemini_client = GeminiClient.get_instance()
            response = gemini_client.generate(prompt)
        except GeminiConfigurationError as e:
            raise GeminiConfigurationError(
                f"Failed to initialize Gemini client: {str(e)}"
            )
        except GeminiAPIError as e:
            raise GeminiAPIError(
                f"Gemini API request failed: {str(e)}"
            )

        # Step 4: Parse returned JSON
        analysis_result = AnalysisService._parse_response(response)

        # Step 5: Validate response structure
        AnalysisService._validate_response(analysis_result)

        # Step 6: Return parsed dictionary
        return analysis_result

    @staticmethod
    def _validate_input(text: str) -> None:
        """
        Validate input text.

        Args:
            text: Text to validate

        Raises:
            AnalysisValidationError: If text is invalid
        """
        if not text:
            raise AnalysisValidationError(
                "Input text cannot be empty. Provide text content to analyze."
            )

        if not isinstance(text, str):
            raise AnalysisValidationError(
                "Input text must be a string."
            )

        text_stripped = text.strip()
        if not text_stripped:
            raise AnalysisValidationError(
                "Input text cannot be empty or contain only whitespace."
            )

        if len(text_stripped) < 10:
            raise AnalysisValidationError(
                "Input text must contain at least 10 characters for meaningful analysis."
            )

    @staticmethod
    def _parse_response(response: str) -> Dict[str, Any]:
        """
        Parse JSON response from Gemini.

        Args:
            response: Response text from Gemini API

        Returns:
            Parsed JSON as dictionary

        Raises:
            AnalysisParseError: If response is not valid JSON
        """
        if not response or not isinstance(response, str):
            raise AnalysisParseError(
                "Gemini API returned an invalid response (empty or not a string)."
            )

        response_stripped = response.strip()

        # Handle case where response is wrapped in markdown code block
        if response_stripped.startswith("```json"):
            response_stripped = response_stripped[7:]  # Remove ```json
        elif response_stripped.startswith("```"):
            response_stripped = response_stripped[3:]  # Remove ```

        if response_stripped.endswith("```"):
            response_stripped = response_stripped[:-3]  # Remove trailing ```

        response_stripped = response_stripped.strip()

        try:
            parsed = json.loads(response_stripped)
            if not isinstance(parsed, dict):
                raise AnalysisParseError(
                    "Gemini API response is not a JSON object (expected dict, got {})".format(
                        type(parsed).__name__
                    )
                )
            return parsed

        except json.JSONDecodeError as e:
            raise AnalysisParseError(
                f"Failed to parse Gemini API response as JSON: {str(e)}. "
                f"Response: {response_stripped[:100]}..."
            )

    @staticmethod
    def _validate_response(analysis: Dict[str, Any]) -> None:
        """
        Validate analysis response structure.

        Args:
            analysis: Parsed analysis dictionary

        Raises:
            AnalysisParseError: If structure is invalid
        """
        if not isinstance(analysis, dict):
            raise AnalysisParseError(
                "Analysis result must be a dictionary."
            )

        # Check required fields
        missing_fields = AnalysisService.REQUIRED_FIELDS - set(analysis.keys())
        if missing_fields:
            raise AnalysisParseError(
                "Analysis response missing required fields: {}".format(
                    ", ".join(sorted(missing_fields))
                )
            )

        # Validate field types
        if not isinstance(analysis.get("summary"), str):
            raise AnalysisParseError(
                "Field 'summary' must be a string."
            )

        if not isinstance(analysis.get("overall_sentiment"), dict):
            raise AnalysisParseError(
                "Field 'overall_sentiment' must be a dictionary."
            )

        sentiment = analysis.get("overall_sentiment", {})
        missing_sentiment = AnalysisService.SENTIMENT_FIELDS - set(sentiment.keys())
        if missing_sentiment:
            raise AnalysisParseError(
                "Field 'overall_sentiment' missing required keys: {}".format(
                    ", ".join(sorted(missing_sentiment))
                )
            )

        # Validate sentiment values are numeric
        for field in ["positive", "neutral", "negative"]:
            value = sentiment.get(field)
            if not isinstance(value, (int, float)):
                raise AnalysisParseError(
                    "Field 'overall_sentiment.{}' must be numeric, got {}".format(
                        field, type(value).__name__
                    )
                )
            if value < 0:
                raise AnalysisParseError(
                    "Field 'overall_sentiment.{}' must be non-negative.".format(field)
                )

        # Validate list fields
        list_fields = ["themes", "pain_points", "personas", "feature_requests", "recommendations"]
        for field in list_fields:
            value = analysis.get(field)
            if not isinstance(value, list):
                raise AnalysisParseError(
                    "Field '{}' must be a list, got {}".format(field, type(value).__name__)
                )

            # Ensure all items are strings
            for item in value:
                if not isinstance(item, str):
                    raise AnalysisParseError(
                        "Field '{}' contains non-string item: {}".format(field, type(item).__name__)
                    )
