"""
Report routes for generating professional reports from analysis results.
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
from app.services.response_cache import cache_report_response, get_cached_report_response


router = APIRouter()


class ReportResponse(BaseModel):
    """Response body for report endpoint."""

    report: str = Field(..., description="Generated professional report")


@router.get("/{session_id}", response_model=ReportResponse)
async def generate_report(
    session_id: int,
    db: Session = Depends(get_db),
) -> ReportResponse:
    """
    Generate a professional report from analysis results.

    Creates a comprehensive report based on the analysis results of a session.

    Workflow:
    1. Retrieve the session
    2. Verify analysis_result exists
    3. Parse analysis JSON
    4. Generate report prompt
    5. Send to Gemini
    6. Return report

    Args:
        session_id: ID of the analysis session
        db: Database session

    Returns:
        Report response with generated report

    Raises:
        HTTPException:
            - 404: Session not found
            - 400: Analysis result missing or invalid JSON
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
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Invalid analysis results format: {str(e)}"
        )

    # Step 4: Generate report prompt
    report_prompt = PromptBuilder.build_report_prompt(analysis)

    # Step 5: Send to Gemini with cache fallback
    report = None
    try:
        gemini_client = GeminiClient.get_instance()
        report = gemini_client.generate(report_prompt)
        # Cache the successful response for future use
        cache_report_response(session_id, report)
    except GeminiConfigurationError as e:
        # Try to get from cache as fallback
        cached_report = get_cached_report_response(session_id)
        if cached_report:
            report = cached_report
            # Return cached response with note
            return ReportResponse(report=f"[Cached Report]\n\n{report}")
        else:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"Report generation service configuration error: {str(e)}"
            )
    except GeminiAPIError as e:
        # Try to get from cache as fallback
        cached_report = get_cached_report_response(session_id)
        if cached_report:
            report = cached_report
            # Return cached response with note
            return ReportResponse(report=f"[Cached Report]\n\n{report}")
        
        # Check if it's a service unavailable error
        error_msg = str(e).lower()
        if "unavailable" in error_msg or "503" in error_msg:
            raise HTTPException(
                status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
                detail=f"Report generation service temporarily unavailable: {str(e)}"
            )
        else:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"Report generation service error: {str(e)}"
            )

    # Step 6: Return report
    return ReportResponse(report=report)



@router.get("/status")
async def report_status():
    """Get report service status."""
    return {"status": "working"}
