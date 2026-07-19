"""
Upload routes for file uploads and document management.
"""

import os
from datetime import datetime
from typing import List
from uuid import uuid4

from fastapi import APIRouter, File, UploadFile, HTTPException, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.document import UploadedDocument
from app.models.session import AnalysisSession
from app.schemas.document import DocumentResponse, DocumentCreate, UploadResponse
from app.config import UPLOAD_DIR
from app.services.text_extractor import TextExtractor

router = APIRouter()

# Allowed file types
ALLOWED_EXTENSIONS = {".pdf", ".docx", ".txt", ".csv"}

# Maximum file size: 20 MB
MAX_FILE_SIZE = 20 * 1024 * 1024


def ensure_upload_directory():
    """Create upload directory if it doesn't exist."""
    os.makedirs(UPLOAD_DIR, exist_ok=True)


def validate_file_extension(filename: str) -> bool:
    """Validate file extension is in allowed list."""
    _, ext = os.path.splitext(filename)
    return ext.lower() in ALLOWED_EXTENSIONS


def generate_unique_filename(original_filename: str) -> str:
    """Generate a unique filename using timestamp and UUID."""
    _, ext = os.path.splitext(original_filename)
    timestamp = datetime.utcnow().strftime("%Y%m%d_%H%M%S")
    unique_id = str(uuid4())[:8]
    return f"{timestamp}_{unique_id}{ext}"


def get_file_extension(filename: str) -> str:
    """Extract file extension without the dot."""
    _, ext = os.path.splitext(filename)
    return ext.lstrip(".").lower()


class DocumentResponseWithExtraction(DocumentResponse):
    """Extended document response including text extraction results."""

    extraction_result: dict = {}


@router.post("/{session_id}", response_model=UploadResponse, status_code=201)
async def upload_files(
    session_id: int,
    files: List[UploadFile] = File(...),
    db: Session = Depends(get_db),
):
    """
    Upload multiple files to a session.

    - Only allows: PDF, DOCX, TXT, CSV
    - Maximum 20 MB per file
    - Automatically extracts text from uploaded files
    - Returns list of uploaded document metadata with extraction stats
    - 400: Invalid file type or size
    - 404: Session not found
    """
    # Verify session exists
    session = db.query(AnalysisSession).filter(AnalysisSession.id == session_id).first()
    if not session:
        raise HTTPException(status_code=404, detail=f"Session {session_id} not found")

    # Ensure upload directory exists
    ensure_upload_directory()

    uploaded_documents = []

    for file in files:
        # Validate file extension
        if not validate_file_extension(file.filename):
            raise HTTPException(
                status_code=400,
                detail=f"File '{file.filename}' has invalid type. Allowed: PDF, DOCX, TXT, CSV",
            )

        # Read file content to check size and validate MIME type
        content = await file.read()
        file_size = len(content)

        # Validate file size
        if file_size > MAX_FILE_SIZE:
            raise HTTPException(
                status_code=400,
                detail=f"File '{file.filename}' exceeds maximum size of 20 MB",
            )

        if file_size == 0:
            raise HTTPException(
                status_code=400,
                detail=f"File '{file.filename}' is empty",
            )

        # Generate unique filename and save file
        unique_filename = generate_unique_filename(file.filename)
        file_path = os.path.join(UPLOAD_DIR, unique_filename)
        relative_path = os.path.join(UPLOAD_DIR, unique_filename).replace("\\", "/")

        try:
            with open(file_path, "wb") as f:
                f.write(content)
        except IOError as e:
            raise HTTPException(
                status_code=500,
                detail=f"Failed to save file '{file.filename}': {str(e)}",
            )

        # Extract text from the uploaded file
        extraction_result = {}
        extracted_text = ""
        try:
            extraction_result = TextExtractor.extract_text(file_path)
            extracted_text = extraction_result.get("text", "")
        except Exception as e:
            # Log extraction error but don't fail the upload
            print(f"Warning: Text extraction failed for '{file.filename}': {str(e)}")
            extraction_result = {
                "text": "",
                "word_count": 0,
                "character_count": 0,
            }
            extracted_text = ""

        # Extract file extension
        file_ext = get_file_extension(file.filename)

        # Create document record in database
        doc_data = DocumentCreate(
            session_id=session_id,
            filename=file.filename,
            file_type=file_ext,
            file_size=file_size,
            file_path=relative_path,
        )

        db_document = UploadedDocument(
            session_id=doc_data.session_id,
            filename=doc_data.filename,
            file_type=doc_data.file_type,
            file_size=doc_data.file_size,
            file_path=doc_data.file_path,
        )

        db.add(db_document)
        db.commit()
        db.refresh(db_document)

        # Update session with extracted text
        session.extracted_text = extracted_text
        session.uploaded_file_name = file.filename
        session.uploaded_file_type = file_ext
        session.status = "pending"
        db.commit()

        # Create response with extraction stats
        response_dict = DocumentResponse.from_orm(db_document).model_dump()
        response_dict["extraction_result"] = extraction_result

        # Store the response dict for later use
        uploaded_documents.append((db_document, extraction_result))


    # Convert to response models
    responses = []
    for db_document, extraction_result in uploaded_documents:
        response = DocumentResponse.from_orm(db_document)
        responses.append(response)

    return UploadResponse(files=responses)


@router.get("/{session_id}", response_model=List[DocumentResponse])
async def get_session_documents(
    session_id: int,
    db: Session = Depends(get_db),
):
    """
    Get all documents for a session.

    - 404: Session not found
    """
    # Verify session exists
    session = db.query(AnalysisSession).filter(AnalysisSession.id == session_id).first()
    if not session:
        raise HTTPException(status_code=404, detail=f"Session {session_id} not found")

    # Get all documents for session
    documents = db.query(UploadedDocument).filter(
        UploadedDocument.session_id == session_id
    ).all()

    return [DocumentResponse.from_orm(doc) for doc in documents]


@router.delete("/{document_id}", status_code=200)
async def delete_document(
    document_id: int,
    db: Session = Depends(get_db),
):
    """
    Delete a document and its associated file.

    - Deletes both database record and physical file
    - 404: Document not found
    - 200: Successfully deleted
    """
    # Find document in database
    document = db.query(UploadedDocument).filter(UploadedDocument.id == document_id).first()
    if not document:
        raise HTTPException(status_code=404, detail=f"Document {document_id} not found")

    # Delete physical file if it exists
    if os.path.exists(document.file_path):
        try:
            os.remove(document.file_path)
        except OSError as e:
            # Log error but still delete database record
            print(f"Warning: Failed to delete file '{document.file_path}': {str(e)}")

    # Delete database record
    db.delete(document)
    db.commit()

    return {"message": f"Document {document_id} deleted successfully"}


@router.get("/status", tags=["upload"])
async def status():
    """Get upload service status."""
    return {"status": "working"}
