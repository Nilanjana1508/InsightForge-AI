"""
Chat routes for AI-powered question answering using analysis results.
"""

import json
from typing import Dict, Any

from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.session import AnalysisSession
from app.services.prompt_builder import PromptBuilder
from app.services.gemini_client import GeminiClient, GeminiAPIError, GeminiConfigurationError
from app.services.response_cache import cache_chat_response, get_cached_chat_response


router = APIRouter()


class ChatRequest(BaseModel):
    """Request body for chat endpoint."""

    question: str = Field(..., min_length=1, max_length=1000, description="User question")


class ChatResponse(BaseModel):
    """Response body for chat endpoint."""

    answer: str = Field(..., description="AI-generated answer")


@router.post("/{session_id}", response_model=ChatResponse)
async def chat_with_analysis(
    session_id: int,
    request: ChatRequest,
    db: Session = Depends(get_db),
) -> ChatResponse:
    """
    Answer a question using analysis results from a session.

    Uses the AnalysisService results to provide context-aware answers via Gemini.

    Workflow:
    1. Retrieve the session
    2. Verify analysis_result exists
    3. Parse analysis JSON
    4. Generate chat prompt with context
    5. Send to Gemini
    6. Return answer

    Args:
        session_id: ID of the analysis session
        request: Chat request containing the question
        db: Database session

    Returns:
        Chat response with AI-generated answer

    Raises:
        HTTPException:
            - 404: Session not found
            - 400: Analysis result missing
            - 500: Gemini configuration or API error
            - 503: Gemini service unavailable
    """
    # Step 1: Retrieve the session
    session = db.query(AnalysisSession).filter(
        AnalysisSession.id == session_id
    ).first()

    if not session:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Analysis session {session_id} not found"
        )

    # Step 2: Verify analysis_result exists
    if not session.analysis_result:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="No analysis results available for this session. Please run analysis first."
        )

    # Step 3: Parse analysis JSON
    try:
        analysis = json.loads(session.analysis_result)
    except json.JSONDecodeError as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to parse analysis results: {str(e)}"
        )

    # Step 4: Generate chat prompt with context

    chat_prompt = PromptBuilder.build_chat_prompt(request.question, analysis)

    # Step 5: Send to Gemini with cache fallback
    answer = None
    try:
        gemini_client = GeminiClient.get_instance()
        answer = gemini_client.generate(chat_prompt)
        # Cache the successful response for future use
        cache_chat_response(session_id, request.question, answer)
    except GeminiConfigurationError as e:
        # Try to get from cache as fallback
        cached_answer = get_cached_chat_response(session_id, request.question)
        if cached_answer:
            answer = cached_answer
            # Return cached response with note
            return ChatResponse(answer=f"[Cached Response] {answer}")
        else:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"Chat service configuration error: {str(e)}"
            )
    except GeminiAPIError as e:
        # Try to get from cache as fallback
        cached_answer = get_cached_chat_response(session_id, request.question)
        if cached_answer:
            answer = cached_answer
            # Return cached response with note
            return ChatResponse(answer=f"[Cached Response] {answer}")
        
        # Check if it's a service unavailable error
        error_msg = str(e).lower()
        if "unavailable" in error_msg or "503" in error_msg:
            raise HTTPException(
                status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
                detail=f"AI chat service temporarily unavailable: {str(e)}"
            )
        else:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"AI chat service error: {str(e)}"
            )

    # Step 6: Return answer
    return ChatResponse(answer=answer)

    # Step 6: Return answer
    return ChatResponse(answer=answer)


@router.get("/status")
async def chat_status():
    """Get chat service status."""
    return {"status": "working"}
