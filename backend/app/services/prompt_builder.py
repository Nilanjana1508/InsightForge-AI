"""
Prompt builder service for constructing AI prompts.

Provides reusable methods for building formatted prompts for various analysis tasks.
"""

from typing import Dict, Any, List
import json


class PromptBuilder:
    """
    Service for constructing well-formatted prompts for Gemini AI.

    Builds structured prompts for analysis, chat, and report generation tasks.
    """

    # JSON schema for analysis results
    ANALYSIS_SCHEMA = {
        "summary": "Brief summary of the analysis",
        "overall_sentiment": {
            "positive": "Number of positive mentions",
            "neutral": "Number of neutral mentions",
            "negative": "Number of negative mentions",
        },
        "themes": "List of main themes identified",
        "pain_points": "List of pain points mentioned",
        "personas": "List of user personas identified",
        "feature_requests": "List of requested features",
        "recommendations": "List of recommendations based on analysis",
    }

    @staticmethod
    def build_analysis_prompt(text: str) -> str:
        """
        Build a prompt for analyzing document text.

        Instructs the AI to analyze the text and return results in a specific JSON format.

        Args:
            text: The text content to analyze

        Returns:
            Formatted prompt string for analysis
        """
        schema_json = json.dumps(PromptBuilder.ANALYSIS_SCHEMA, indent=2)

        prompt = f"""You are an expert Product Intelligence Analyst.
        You analyze customer feedback collected from surveys, interviews, reviews, support tickets and product feedback.
        Your objective is to help product managers understand customer needs and prioritize improvements.
        Analyze the following text and provide insights in the specified JSON format.

TEXT TO ANALYZE:
{text}

INSTRUCTIONS:
1. Carefully read and analyze the provided text.
2. Use ONLY the supplied text.
3. Do NOT fabricate customers, statistics, themes or feature requests.
4. If information is unavailable, return an empty array.
5. Identify key themes, sentiments, pain points, personas and feature requests.
6. Provide practical and actionable recommendations.
7. Return ONLY valid JSON matching the schema below.
8. Do NOT return markdown, code blocks or explanations.
9. Ensure every field in the schema is present.
10. Sentiment counts may be approximate.

RESPONSE SCHEMA:
{schema_json}

RESPONSE (valid JSON only, no markdown):
"""
        return prompt

    @staticmethod
    def build_chat_prompt(question: str, analysis: Dict[str, Any]) -> str:
        """
        Build a prompt for chat-based Q&A with context from prior analysis.

        Uses analysis results to provide context-aware answers.

        Args:
            question: User's question
            analysis: Previous analysis results as dictionary

        Returns:
            Formatted prompt string for chat
        """
        analysis_summary = json.dumps(analysis, indent=2)

        prompt = f"""You are an AI assistant helping users understand document analysis results.

PREVIOUS ANALYSIS RESULTS:
{analysis_summary}

USER QUESTION:
{question}

INSTRUCTIONS:
1. Answer ONLY using the supplied analysis.
2. Do NOT invent facts.
3. Reference specific information from the analysis whenever possible.
4. If the answer cannot be determined from the analysis, clearly state that the information is unavailable.
5. If the question is unrelated to the analysis, politely redirect the user.
6. Keep responses clear, concise and helpful.

RESPONSE:
"""
        return prompt

    @staticmethod
    def build_report_prompt(analysis: Dict[str, Any]) -> str:
        """
        Build a prompt for generating a comprehensive report from analysis results.

        Creates a formatted report suitable for presentation to stakeholders.

        Args:
            analysis: Analysis results as dictionary

        Returns:
            Formatted prompt string for report generation
        """
        analysis_json = json.dumps(analysis, indent=2)

        prompt = f"""Generate a professional and comprehensive report based on the following analysis results.

ANALYSIS DATA:
{analysis_json}

INSTRUCTIONS:
1. Create a well-structured report suitable for business stakeholders
2. Include an executive summary at the top
3. Organize findings by category (themes, pain points, personas, feature requests)
4. Include the sentiment analysis as a key finding
5. Highlight the most important recommendations
6. Use clear sections with headers
7. Make it easy to understand for non-technical readers
8. Include specific data points and percentages where relevant
9. Use professional tone and formatting
10. Keep the report concise but comprehensive (aim for 3-5 pages equivalent)

REPORT FORMAT:
- Executive Summary: Overview of key findings
- Sentiment Analysis: Summary of positive/neutral/negative mentions
- Key Themes: Main themes identified in the data
- User Personas: Description of identified user types
- Pain Points: Key challenges and frustrations
- Feature Requests: Desired features and improvements
- Recommendations: Prioritized actions and next steps
- Conclusion: Final thoughts and implications

RESPONSE:
"""
        return prompt

    @staticmethod
    def build_custom_prompt(instruction: str, context: str = "", data: Dict[str, Any] = None) -> str:
        """
        Build a custom prompt with flexible structure.

        Allows building prompts for custom analysis tasks.

        Args:
            instruction: Main instruction for the AI
            context: Optional background context
            data: Optional data to include in the prompt

        Returns:
            Formatted prompt string
        """
        prompt_parts = []

        if context:
            prompt_parts.append(f"CONTEXT:\n{context}\n")

        prompt_parts.append(f"INSTRUCTION:\n{instruction}\n")

        if data:
            data_json = json.dumps(data, indent=2)
            prompt_parts.append(f"DATA:\n{data_json}\n")

        prompt_parts.append("RESPONSE:\n")

        return "".join(prompt_parts)

    @staticmethod
    def format_analysis_schema_as_markdown() -> str:
        """
        Return the analysis schema formatted as markdown for documentation.

        Returns:
            Markdown formatted schema documentation
        """
        schema = PromptBuilder.ANALYSIS_SCHEMA
        markdown = """# Analysis Response Schema

The AI analysis will return a JSON object with the following structure:

## Fields

### summary (string)
- Brief summary of the analysis findings
- Example: "The feedback shows strong demand for mobile app improvements with 65% positive mentions"

### overall_sentiment (object)
- Sentiment distribution across the analyzed text
- `positive` (integer): Count of positive mentions
- `neutral` (integer): Count of neutral mentions
- `negative` (integer): Count of negative mentions

### themes (array of strings)
- Main themes identified in the text
- Example: ["Mobile experience", "Performance", "Pricing concerns"]

### pain_points (array of strings)
- Key challenges and frustrations mentioned
- Example: ["Slow load times on mobile", "Confusing navigation", "No offline mode"]

### personas (array of strings)
- User personas or customer types identified
- Example: ["Power users", "Enterprise customers", "Price-sensitive segment"]

### feature_requests (array of strings)
- Specific features or improvements requested
- Example: ["Dark mode", "API access", "Better reporting"]

### recommendations (array of strings)
- Actionable recommendations based on analysis
- Example: ["Prioritize mobile performance improvements", "Introduce API tier for enterprise"]

## Example Response

```json
{
  "summary": "User feedback indicates strong demand for mobile improvements with generally positive sentiment",
  "overall_sentiment": {
    "positive": 42,
    "neutral": 18,
    "negative": 12
  },
  "themes": [
    "Mobile app functionality",
    "Performance and speed",
    "User interface design",
    "Pricing structure",
    "Customer support"
  ],
  "pain_points": [
    "Slow mobile app performance",
    "Difficulty navigating complex menus",
    "Limited offline functionality",
    "High subscription cost",
    "Long response times for support"
  ],
  "personas": [
    "Enterprise IT managers",
    "Power users",
    "Price-conscious SMB owners",
    "Casual mobile users"
  ],
  "feature_requests": [
    "Dark mode for mobile app",
    "API access for developers",
    "Advanced reporting and analytics",
    "Batch operations capability",
    "Integration with popular tools"
  ],
  "recommendations": [
    "Optimize mobile app performance as top priority",
    "Redesign navigation based on user feedback",
    "Introduce tiered pricing for cost-conscious segment",
    "Create API tier for enterprise customers",
    "Implement dark mode in next release"
  ]
}
```
"""
        return markdown
