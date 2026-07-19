"""
Session routes for managing analysis sessions.
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.session import AnalysisSession
from app.schemas.session import SessionCreate, SessionUpdate, SessionResponse

router = APIRouter()


@router.post("", response_model=SessionResponse, status_code=status.HTTP_201_CREATED)
async def create_session(
    session_data: SessionCreate,
    db: Session = Depends(get_db)
) -> SessionResponse:
    """
    Create a new analysis session.
    
    Args:
        session_data: Session creation data
        db: Database session
        
    Returns:
        Created session with id and timestamps
    """
    db_session = AnalysisSession(
        project_name=session_data.project_name,
        description=session_data.description,
        analysis_type=session_data.analysis_type,
        priority=session_data.priority,
    )
    db.add(db_session)
    db.commit()
    db.refresh(db_session)
    return db_session


@router.get("", response_model=list[SessionResponse])
async def list_sessions(
    db: Session = Depends(get_db),
    skip: int = 0,
    limit: int = 100
) -> list[SessionResponse]:
    """
    List all analysis sessions with pagination.
    
    Args:
        db: Database session
        skip: Number of sessions to skip
        limit: Maximum number of sessions to return
        
    Returns:
        List of sessions
    """
    sessions = db.query(AnalysisSession).offset(skip).limit(limit).all()
    return sessions


@router.get("/{session_id}", response_model=SessionResponse)
async def get_session(
    session_id: int,
    db: Session = Depends(get_db)
) -> SessionResponse:
    """
    Get a single analysis session by id.
    
    Args:
        session_id: Session id
        db: Database session
        
    Returns:
        Session data
        
    Raises:
        HTTPException: If session not found
    """
    session = db.query(AnalysisSession).filter(AnalysisSession.id == session_id).first()
    if not session:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Session with id {session_id} not found"
        )
    return session


@router.put("/{session_id}", response_model=SessionResponse)
async def update_session(
    session_id: int,
    session_data: SessionUpdate,
    db: Session = Depends(get_db)
) -> SessionResponse:
    """
    Update an existing analysis session.
    
    Args:
        session_id: Session id
        session_data: Updated session data
        db: Database session
        
    Returns:
        Updated session data
        
    Raises:
        HTTPException: If session not found
    """
    session = db.query(AnalysisSession).filter(AnalysisSession.id == session_id).first()
    if not session:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Session with id {session_id} not found"
        )

    # Update only provided fields
    update_data = session_data.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(session, field, value)

    db.commit()
    db.refresh(session)
    return session


@router.delete("/{session_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_session(
    session_id: int,
    db: Session = Depends(get_db)
) -> None:
    """
    Delete an analysis session.
    
    Args:
        session_id: Session id
        db: Database session
        
    Raises:
        HTTPException: If session not found
    """
    session = db.query(AnalysisSession).filter(AnalysisSession.id == session_id).first()
    if not session:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Session with id {session_id} not found"
        )

    db.delete(session)
    db.commit()
