"""
Text extraction service for various document formats.

Supports: PDF, DOCX, TXT, CSV
"""

import os
import csv
from typing import Dict, Any


class TextExtractor:
    """Service for extracting text from various document formats."""

    SUPPORTED_TYPES = {".pdf", ".docx", ".txt", ".csv"}

    @staticmethod
    def extract_text(file_path: str) -> Dict[str, Any]:
        """
        Extract text from a document file.

        Args:
            file_path: Path to the document file

        Returns:
            Dictionary with keys:
            - text: Extracted text content
            - word_count: Number of words
            - character_count: Number of characters

        Raises:
            ValueError: If file type not supported or file not found
        """
        if not os.path.exists(file_path):
            raise ValueError(f"File not found: {file_path}")

        _, ext = os.path.splitext(file_path)
        ext = ext.lower()

        if ext not in TextExtractor.SUPPORTED_TYPES:
            raise ValueError(f"Unsupported file type: {ext}")

        try:
            if ext == ".pdf":
                return TextExtractor._extract_pdf(file_path)
            elif ext == ".docx":
                return TextExtractor._extract_docx(file_path)
            elif ext == ".txt":
                return TextExtractor._extract_txt(file_path)
            elif ext == ".csv":
                return TextExtractor._extract_csv(file_path)
        except Exception as e:
            # Log error but return empty result
            print(f"Error extracting text from {file_path}: {str(e)}")
            return TextExtractor._create_result("")

        return TextExtractor._create_result("")

    @staticmethod
    def _extract_pdf(file_path: str) -> Dict[str, Any]:
        """Extract text from PDF file."""
        try:
            from pypdf import PdfReader
        except ImportError:
            raise ImportError("pypdf library not installed. Install with: pip install pypdf")

        try:
            reader = PdfReader(file_path)
            text_parts = []

            for page_num, page in enumerate(reader.pages):
                try:
                    text = page.extract_text()
                    if text:
                        text_parts.append(text)
                except Exception as e:
                    print(f"Warning: Failed to extract text from page {page_num}: {str(e)}")
                    continue

            extracted_text = "\n".join(text_parts)
            return TextExtractor._create_result(extracted_text)

        except Exception as e:
            raise ValueError(f"Failed to extract text from PDF: {str(e)}")

    @staticmethod
    def _extract_docx(file_path: str) -> Dict[str, Any]:
        """Extract text from DOCX file."""
        try:
            from docx import Document
        except ImportError:
            raise ImportError("python-docx library not installed. Install with: pip install python-docx")

        try:
            doc = Document(file_path)
            text_parts = []

            for paragraph in doc.paragraphs:
                if paragraph.text.strip():
                    text_parts.append(paragraph.text)

            # Also extract text from tables
            for table in doc.tables:
                for row in table.rows:
                    row_text = []
                    for cell in row.cells:
                        if cell.text.strip():
                            row_text.append(cell.text)
                    if row_text:
                        text_parts.append(" | ".join(row_text))

            extracted_text = "\n".join(text_parts)
            return TextExtractor._create_result(extracted_text)

        except Exception as e:
            raise ValueError(f"Failed to extract text from DOCX: {str(e)}")

    @staticmethod
    def _extract_txt(file_path: str) -> Dict[str, Any]:
        """Extract text from TXT file."""
        try:
            # Try UTF-8 first
            try:
                with open(file_path, "r", encoding="utf-8") as f:
                    text = f.read()
            except UnicodeDecodeError:
                # Fallback to latin-1
                with open(file_path, "r", encoding="latin-1") as f:
                    text = f.read()

            return TextExtractor._create_result(text)

        except Exception as e:
            raise ValueError(f"Failed to extract text from TXT: {str(e)}")

    @staticmethod
    def _extract_csv(file_path: str) -> Dict[str, Any]:
        """Extract text from CSV file."""
        try:
            text_parts = []

            with open(file_path, "r", encoding="utf-8", newline="") as f:
                reader = csv.reader(f)
                for row_num, row in enumerate(reader):
                    if row:
                        # Convert row to readable string
                        row_text = ", ".join(str(cell).strip() for cell in row if cell.strip())
                        if row_text:
                            text_parts.append(row_text)

            extracted_text = "\n".join(text_parts)
            return TextExtractor._create_result(extracted_text)

        except UnicodeDecodeError:
            # Retry with latin-1 encoding
            try:
                text_parts = []
                with open(file_path, "r", encoding="latin-1", newline="") as f:
                    reader = csv.reader(f)
                    for row_num, row in enumerate(reader):
                        if row:
                            row_text = ", ".join(str(cell).strip() for cell in row if cell.strip())
                            if row_text:
                                text_parts.append(row_text)

                extracted_text = "\n".join(text_parts)
                return TextExtractor._create_result(extracted_text)

            except Exception as e:
                raise ValueError(f"Failed to extract text from CSV: {str(e)}")

        except Exception as e:
            raise ValueError(f"Failed to extract text from CSV: {str(e)}")

    @staticmethod
    def _create_result(text: str) -> Dict[str, Any]:
        """
        Create a standardized extraction result.

        Args:
            text: Extracted text

        Returns:
            Dictionary with text, word_count, and character_count
        """
        # Clean up text
        text = text.strip() if text else ""

        # Calculate word count (split by whitespace)
        words = text.split() if text else []
        word_count = len(words)

        # Calculate character count (total characters including spaces)
        character_count = len(text)

        return {
            "text": text,
            "word_count": word_count,
            "character_count": character_count,
        }
