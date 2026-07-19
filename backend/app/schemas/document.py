"""
Pydantic schemas for document operations.
"""

from datetime import datetime
from typing import List
from pydantic import BaseModel, Field


class DocumentCreate(BaseModel):
    """
    Schema for creating a new document record.

    Attributes:
        session_id: ID of the analysis session
        filename: Original filename of the document
        file_type: File type/extension (pdf, docx, txt, csv)
        file_size: Size of the file in bytes
        file_path: Relative path where file is stored
    """

    session_id: int = Field(..., gt=0)
    filename: str = Field(..., min_length=1, max_length=255)
    file_type: str = Field(..., min_length=1, max_length=10)
    file_size: int = Field(..., gt=0)
    file_path: str = Field(..., min_length=1, max_length=500)


class DocumentResponse(BaseModel):
    """
    Schema for document API responses.
    Includes all fields including document_id and upload_time.

    Attributes:
        document_id: Document ID
        session_id: ID of the analysis session
        filename: Original filename of the document
        file_type: File type/extension (pdf, docx, txt, csv)
        file_size: Size of the file in bytes
        file_path: Relative path where file is stored
        upload_time: Timestamp when document was uploaded
    """

    document_id: int = Field(alias="id")
    session_id: int
    filename: str
    file_type: str
    file_size: int
    file_path: str
    upload_time: datetime

    class Config:
        from_attributes = True
        populate_by_name = True


class UploadResponse(BaseModel):
    """
    Wrapper response for file uploads containing list of uploaded files.
    
    Attributes:
        files: List of uploaded document responses
    """
    
    files: List[DocumentResponse]
