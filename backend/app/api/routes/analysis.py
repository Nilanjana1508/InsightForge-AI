"""
Analysis routes for AI-powered document analysis.
"""

import json
from datetime import datetime

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.session import AnalysisSession
from app.services.analysis_service import (
    AnalysisService,
    AnalysisValidationError,
    AnalysisParseError,
)
from app.services.gemini_client import GeminiAPIError, GeminiConfigurationError

router = APIRouter()


@router.post("/{session_id}")
async def run_analysis(
    session_id: int,
    db: Session = Depends(get_db),
):
    """
    Run AI analysis on extracted text from a session.

    Workflow:
    1. Retrieve the session
    2. Verify extracted_text exists
    3. Set status to 'analyzing'
    4. Call AnalysisService.analyze_text()
    5. Store analysis result and completion time
    6. Set status to 'completed'
    7. Return analysis JSON

    Args:
        session_id: ID of the analysis session
        db: Database session

    Returns:
        Analysis results as JSON dictionary

    Raises:
        HTTPException:
            - 404: Session not found
            - 400: Extracted text missing or empty
            - 500: Analysis failed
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

    # Step 2: Verify extracted_text exists and is not empty
    if not session.extracted_text or not session.extracted_text.strip():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Extracted text is missing or empty. Upload and extract a document first."
        )

    # Step 3: Set status to 'analyzing' and save
    session.status = "analyzing"
    db.commit()

    try:
        # Step 4: Call AnalysisService
        analysis_result = AnalysisService.analyze_text(session.extracted_text)

        # Step 5: Store analysis result and completion time
        session.analysis_result = json.dumps(analysis_result)
        session.analysis_completed_at = datetime.utcnow()

        # Step 6: Clear error message and set status to 'completed'
        session.error_message = None
        session.status = "completed"

        # Step 7: Save all changes
        db.commit()

        # Step 8: Return analysis JSON
        return analysis_result

    except AnalysisValidationError as e:
        # Input validation failed
        error_msg = str(e)
        session.error_message = error_msg
        session.status = "failed"
        db.commit()

        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Analysis validation error: {error_msg}"
        )

    except AnalysisParseError as e:
        # JSON parsing or response validation failed
        error_msg = str(e)
        session.error_message = error_msg
        session.status = "failed"
        db.commit()

        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to parse analysis response: {error_msg}"
        )

    except GeminiConfigurationError as e:
        # Gemini client configuration issue
        error_msg = str(e)
        session.error_message = error_msg
        session.status = "failed"
        db.commit()

        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Analysis service configuration error: {error_msg}"
        )

    except GeminiAPIError as e:
        # Gemini API request failed
        error_msg = str(e)
        session.error_message = error_msg
        session.status = "failed"
        db.commit()

        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail=f"AI analysis service error: {error_msg}"
        )

    except Exception as e:
        # Unexpected error
        error_msg = f"Unexpected error during analysis: {str(e)}"
        session.error_message = error_msg
        session.status = "failed"
        db.commit()

        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=error_msg
        )


@router.get("/status")
async def get_status():
    """Get analysis service status."""
    return {"status": "working"}
