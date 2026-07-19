"""
UploadedDocument model for database.
"""

from datetime import datetime
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from app.database import Base


class UploadedDocument(Base):
    """
    SQLAlchemy model for storing uploaded document metadata.

    Attributes:
        id: Primary key, auto-incrementing integer
        session_id: Foreign key reference to AnalysisSession
        filename: Original filename of the uploaded document
        file_type: File type/extension (pdf, docx, txt, csv)
        file_size: Size of the file in bytes
        file_path: Relative path where file is stored
        upload_time: Timestamp when document was uploaded
    """

    __tablename__ = "uploaded_documents"

    id = Column(Integer, primary_key=True, index=True)
    session_id = Column(Integer, ForeignKey("analysis_sessions.id"), nullable=False, index=True)
    filename = Column(String(255), nullable=False)
    file_type = Column(String(10), nullable=False)
    file_size = Column(Integer, nullable=False)
    file_path = Column(String(500), nullable=False)
    upload_time = Column(DateTime, nullable=False, default=datetime.utcnow)

    def __repr__(self):
        return f"<UploadedDocument(id={self.id}, filename={self.filename}, session_id={self.session_id})>"
