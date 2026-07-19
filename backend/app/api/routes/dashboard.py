"""
Dashboard routes for viewing analysis session information.
"""

import json
from typing import List, Dict, Any, Optional

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.session import AnalysisSession

router = APIRouter()


@router.get("/sessions", response_model=None)
async def list_sessions(
    db: Session = Depends(get_db),
) -> List[Dict[str, Any]]:
    """
    List all analysis sessions ordered by creation date (newest first).

    Returns key metadata for each session suitable for list/grid views.

    Returns:
        List of session summaries with:
        - id: Session ID
        - project_name: Project name
        - analysis_type: Type of analysis
        - priority: Priority level
        - status: Current status (pending, analyzing, completed, failed)
        - uploaded_file_name: Name of uploaded file (if any)
        - created_at: Session creation timestamp
        - analysis_completed_at: Analysis completion timestamp (if completed)
    """
    sessions = db.query(AnalysisSession).order_by(
        AnalysisSession.created_at.desc()
    ).all()

    sessions_list = []
    for session in sessions:
        summary = {
            "id": session.id,
            "project_name": session.project_name,
            "analysis_type": session.analysis_type,
            "priority": session.priority,
            "status": session.status,
            "uploaded_file_name": session.uploaded_file_name,
            "created_at": session.created_at,
            "analysis_completed_at": session.analysis_completed_at,
        }
        sessions_list.append(summary)

    return sessions_list


@router.get("/session/{session_id}", response_model=None)
async def get_session_details(
    session_id: int,
    db: Session = Depends(get_db),
) -> Dict[str, Any]:
    """
    Get complete details for a single analysis session.

    Returns all metadata and content including extracted text and analysis results.

    Args:
        session_id: ID of the analysis session

    Returns:
        Complete session details with:
        - id: Session ID
        - project_name: Project name
        - description: Session description
        - analysis_type: Type of analysis
        - priority: Priority level
        - status: Current status
        - created_at: Creation timestamp
        - updated_at: Last update timestamp
        - uploaded_file_name: Uploaded file name
        - uploaded_file_type: File type/extension
        - extracted_text: Full extracted text content
        - analysis_result: Parsed analysis JSON object (if available)
        - error_message: Error message (if any)
        - analysis_completed_at: Completion timestamp

    Raises:
        HTTPException: 404 if session not found
    """
    session = db.query(AnalysisSession).filter(
        AnalysisSession.id == session_id
    ).first()

    if not session:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Analysis session {session_id} not found"
        )

    # Parse analysis_result JSON if it exists
    analysis_result = None
    if session.analysis_result:
        try:
            analysis_result = json.loads(session.analysis_result)
        except json.JSONDecodeError:
            # If parsing fails, include raw string
            analysis_result = session.analysis_result

    detail = {
        "id": session.id,
        "project_name": session.project_name,
        "description": session.description,
        "analysis_type": session.analysis_type,
        "priority": session.priority,
        "status": session.status,
        "created_at": session.created_at,
        "updated_at": session.updated_at,
        "uploaded_file_name": session.uploaded_file_name,
        "uploaded_file_type": session.uploaded_file_type,
        "extracted_text": session.extracted_text,
        "analysis_result": analysis_result,
        "error_message": session.error_message,
        "analysis_completed_at": session.analysis_completed_at,
    }

    return detail
