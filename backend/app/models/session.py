"""
AnalysisSession model for database.
"""

from datetime import datetime
from sqlalchemy import Column, Integer, String, DateTime, Text
from app.database import Base


class AnalysisSession(Base):
    """
    SQLAlchemy model for storing analysis session data.
    
    Supports the complete document analysis workflow from upload to AI analysis.
    
    Attributes:
        id: Primary key, auto-incrementing integer
        project_name: Name of the project, required
        description: Optional description of the session
        analysis_type: Type of analysis to perform, required
        priority: Priority level of the session, required
        status: Current status of the session, defaults to 'pending'
        created_at: Timestamp when session was created
        updated_at: Timestamp when session was last updated
        uploaded_file_name: Original name of the uploaded file
        uploaded_file_type: File type or extension (pdf, docx, txt, csv, etc.)
        extracted_text: Full text extracted from the uploaded document
        analysis_result: AI analysis results stored as JSON string
        error_message: Any processing or analysis error encountered
        analysis_completed_at: Timestamp when analysis successfully completes
    """

    __tablename__ = "analysis_sessions"

    id = Column(Integer, primary_key=True, index=True)
    project_name = Column(String(255), nullable=False, index=True)
    description = Column(String(1000), nullable=True)
    analysis_type = Column(String(100), nullable=False)
    priority = Column(String(50), nullable=False)
    status = Column(String(100), nullable=False, default="pending")
    created_at = Column(DateTime, nullable=False, default=datetime.utcnow)
    updated_at = Column(DateTime, nullable=False, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Document upload workflow fields
    uploaded_file_name = Column(String(255), nullable=True)
    uploaded_file_type = Column(String(50), nullable=True)
    
    # Document extraction workflow fields
    extracted_text = Column(Text, nullable=True)
    
    # AI analysis workflow fields
    analysis_result = Column(Text, nullable=True)
    error_message = Column(Text, nullable=True)
    analysis_completed_at = Column(DateTime, nullable=True)

    def __repr__(self):
        return f"<AnalysisSession(id={self.id}, project_name={self.project_name}, status={self.status})>"
