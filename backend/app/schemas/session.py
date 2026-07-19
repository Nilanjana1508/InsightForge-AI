"""
Pydantic schemas for session operations.
"""

from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field


class SessionCreate(BaseModel):
    """
    Schema for creating a new analysis session.
    
    Attributes:
        project_name: Name of the project
        description: Optional description of the session
        analysis_type: Type of analysis to perform
        priority: Priority level of the session
    """

    project_name: str = Field(..., min_length=1, max_length=255)
    description: Optional[str] = Field(None, max_length=1000)
    analysis_type: str = Field(..., min_length=1, max_length=100)
    priority: str = Field(..., min_length=1, max_length=50)


class SessionUpdate(BaseModel):
    """
    Schema for updating an analysis session.
    All fields are optional for partial updates.
    
    Attributes:
        project_name: Name of the project
        description: Optional description of the session
        analysis_type: Type of analysis to perform
        priority: Priority level of the session
        status: Current status of the session
    """

    project_name: Optional[str] = Field(None, min_length=1, max_length=255)
    description: Optional[str] = Field(None, max_length=1000)
    analysis_type: Optional[str] = Field(None, min_length=1, max_length=100)
    priority: Optional[str] = Field(None, min_length=1, max_length=50)
    status: Optional[str] = Field(None, min_length=1, max_length=50)


class SessionResponse(BaseModel):
    """
    Schema for session API responses.
    Includes all fields including id and timestamps.
    
    Attributes:
        id: Session ID
        project_name: Name of the project
        description: Optional description of the session
        analysis_type: Type of analysis to perform
        priority: Priority level of the session
        status: Current status of the session
        created_at: Timestamp when session was created
        updated_at: Timestamp when session was last updated
    """

    id: int
    project_name: str
    description: Optional[str]
    analysis_type: str
    priority: str
    status: str
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
