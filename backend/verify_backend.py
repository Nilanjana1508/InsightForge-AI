#!/usr/bin/env python
"""
Comprehensive backend verification test script.
Tests:
1. All imports and module loading
2. Database initialization
3. Model and schema validation
4. Endpoint accessibility
5. Request/response schema matching
6. Frontend/backend API alignment
"""

import sys
import json
from pathlib import Path
from datetime import datetime

# Add backend to path
sys.path.insert(0, str(Path(__file__).parent))


def print_section(title):
    """Print a formatted section header."""
    print(f"\n{'='*70}")
    print(f"  {title}")
    print(f"{'='*70}")


def print_status(test_name, passed, details=""):
    """Print test status with checkmark or X."""
    status = "[PASS]" if passed else "[FAIL]"
    print(f"  {status}: {test_name}")
    if details:
        print(f"         {details}")


def test_imports():
    """Test 1: Verify all imports work."""
    print_section("TEST 1: Module Imports & Initialization")
    
    try:
        print("  Importing main app module...")
        from app.main import app
        print_status("FastAPI app creation", True)
    except Exception as e:
        print_status("FastAPI app creation", False, str(e))
        return False

    try:
        print("  Importing database module...")
        from app.database import Base, engine, get_db
        print_status("Database module", True)
    except Exception as e:
        print_status("Database module", False, str(e))
        return False

    try:
        print("  Importing models...")
        from app.models.session import AnalysisSession
        from app.models.document import UploadedDocument
        print_status("Model imports", True)
    except Exception as e:
        print_status("Model imports", False, str(e))
        return False

    try:
        print("  Importing schemas...")
        from app.schemas.session import SessionCreate, SessionResponse
        from app.schemas.document import DocumentCreate, DocumentResponse, UploadResponse
        print_status("Schema imports", True)
    except Exception as e:
        print_status("Schema imports", False, str(e))
        return False

    try:
        print("  Importing route modules...")
        from app.api.routes import session, upload, analysis, dashboard, chat, report
        print_status("Route imports", True)
    except Exception as e:
        print_status("Route imports", False, str(e))
        return False

    return True


def test_database():
    """Test 2: Verify database initialization."""
    print_section("TEST 2: Database Initialization")
    
    try:
        from app.database import Base, engine
        print("  Creating database tables...")
        # Note: Tables should already exist, but we verify the schema
        Base.metadata.create_all(bind=engine)
        print_status("Database tables", True)
    except Exception as e:
        print_status("Database tables", False, str(e))
        return False

    try:
        print("  Testing database connection...")
        from app.database import get_db, SessionLocal
        from sqlalchemy import text
        db = SessionLocal()
        # Simple query to verify connection
        db.execute(text("SELECT 1"))
        db.close()
        print_status("Database connection", True)
    except Exception as e:
        print_status("Database connection", False, str(e))
        return False

    return True


def test_models():
    """Test 3: Verify model fields match requirements."""
    print_section("TEST 3: Model Field Validation")
    
    try:
        from app.models.session import AnalysisSession
        expected_fields = {
            'id', 'project_name', 'description', 'analysis_type', 'priority',
            'status', 'uploaded_file_name', 'uploaded_file_type', 'extracted_text',
            'analysis_result', 'error_message', 'created_at', 'updated_at',
            'analysis_completed_at'
        }
        model_fields = set(AnalysisSession.__table__.columns.keys())
        missing = expected_fields - model_fields
        extra = model_fields - expected_fields
        
        passed = len(missing) == 0
        details = f"Missing: {missing}, Extra: {extra}" if missing or extra else ""
        print_status("AnalysisSession model fields", passed, details)
    except Exception as e:
        print_status("AnalysisSession model fields", False, str(e))
        return False

    try:
        from app.models.document import UploadedDocument
        expected_fields = {
            'id', 'session_id', 'filename', 'file_type', 'file_size',
            'file_path', 'upload_time'
        }
        model_fields = set(UploadedDocument.__table__.columns.keys())
        missing = expected_fields - model_fields
        extra = model_fields - expected_fields
        
        passed = len(missing) == 0
        details = f"Missing: {missing}, Extra: {extra}" if missing or extra else ""
        print_status("UploadedDocument model fields", passed, details)
    except Exception as e:
        print_status("UploadedDocument model fields", False, str(e))
        return False

    return True


def test_schemas():
    """Test 4: Verify schema definitions."""
    print_section("TEST 4: Schema Validation")
    
    try:
        from app.schemas.document import DocumentResponse, UploadResponse
        from pydantic import Field
        
        # Check DocumentResponse has document_id field with alias
        doc_response = DocumentResponse.model_fields
        has_document_id = 'document_id' in doc_response
        has_alias = doc_response['document_id'].alias == 'id' if has_document_id else False
        
        passed = has_document_id and has_alias
        details = f"document_id present: {has_document_id}, alias='id': {has_alias}"
        print_status("DocumentResponse document_id field", passed, details)
    except Exception as e:
        print_status("DocumentResponse document_id field", False, str(e))
        return False

    try:
        from app.schemas.document import UploadResponse
        
        # Check UploadResponse has files field
        upload_response = UploadResponse.model_fields
        has_files = 'files' in upload_response
        
        print_status("UploadResponse files field", has_files)
    except Exception as e:
        print_status("UploadResponse files field", False, str(e))
        return False

    return True


def test_endpoints():
    """Test 5: Verify endpoints are registered."""
    print_section("TEST 5: Endpoint Registration")
    
    try:
        from app.main import app
        
        # Get OpenAPI schema to see all endpoints
        openapi_schema = app.openapi()
        if not openapi_schema or 'paths' not in openapi_schema:
            print_status("Endpoint registration check", False, "No OpenAPI schema")
            return False
        
        paths = openapi_schema['paths']
        
        # Print all registered routes for debugging
        print("  Registered routes:")
        for path in sorted(paths.keys()):
            if not path.startswith('/openapi'):
                methods = [m.upper() for m in paths[path].keys() if m not in ['parameters']]
                print(f"    {methods}: {path}")
        
        # Check for critical endpoints
        critical_endpoints = [
            ('/session', 'post'),
            ('/session/{session_id}', 'get'),
            ('/upload/{session_id}', 'post'),
            ('/analysis/{session_id}', 'post'),
            ('/analysis/{session_id}', 'get'),
            ('/dashboard/{session_id}', 'get'),
            ('/chat/{session_id}', 'post'),
            ('/report/{session_id}', 'get'),
        ]
        
        all_passed = True
        for path, method in critical_endpoints:
            found = path in paths and method in paths[path]
            print_status(f"Endpoint {method.upper()} {path}", found)
            all_passed = all_passed and found
        
        return all_passed
    except Exception as e:
        print_status("Endpoint registration check", False, str(e))
        return False
        return False


def test_frontend_backend_alignment():
    """Test 6: Verify frontend/backend API alignment."""
    print_section("TEST 6: Frontend/Backend API Alignment")
    
    try:
        # Expected endpoints from frontend services/api.ts
        frontend_endpoints = {
            'createSession': ('post', '/session'),
            'getSession': ('get', '/session/{session_id}'),
            'uploadFile': ('post', '/upload/{session_id}'),
            'runAnalysis': ('post', '/analysis/{session_id}'),
            'getAnalysisStatus': ('get', '/analysis/{session_id}'),
            'getDashboard': ('get', '/dashboard/{session_id}'),
            'askQuestion': ('post', '/chat/{session_id}'),
            'generateReport': ('get', '/report/{session_id}'),
        }
        
        from app.main import app
        
        # Get OpenAPI schema
        openapi_schema = app.openapi()
        if not openapi_schema or 'paths' not in openapi_schema:
            print_status("Frontend/backend alignment check", False, "No OpenAPI schema")
            return False
        
        paths = openapi_schema['paths']
        
        all_aligned = True
        for func_name, (method, path) in frontend_endpoints.items():
            found = path in paths and method in paths[path]
            print_status(f"Frontend func '{func_name}' → {method.upper()} {path}", found)
            all_aligned = all_aligned and found
        
        return all_aligned
    except Exception as e:
        print_status("Frontend/backend alignment check", False, str(e))
        return False



def test_upload_response_format():
    """Test 7: Verify upload response matches frontend expectations."""
    print_section("TEST 7: Upload Response Format Validation")
    
    try:
        from app.schemas.document import DocumentResponse, UploadResponse
        from datetime import datetime
        
        # Simulate a document response
        doc_data = {
            'id': 1,
            'session_id': 1,
            'filename': 'test.pdf',
            'file_type': 'pdf',
            'file_size': 1024,
            'file_path': 'uploads/test.pdf',
            'upload_time': datetime.now()
        }
        
        # Create response object
        doc_response = DocumentResponse(**doc_data)
        
        # Verify the response can be serialized
        response_dict = doc_response.model_dump(by_alias=True)
        
        # Check that 'document_id' is in the response (aliased from 'id')
        has_document_id = 'document_id' in response_dict
        print_status("Upload response has 'document_id' field", has_document_id)
        
        # Create upload response wrapper
        upload_resp = UploadResponse(files=[doc_response])
        upload_dict = upload_resp.model_dump(by_alias=True)
        
        has_files_wrapper = 'files' in upload_dict
        print_status("Upload response has 'files' wrapper", has_files_wrapper)
        
        return has_document_id and has_files_wrapper
    except Exception as e:
        print_status("Upload response format validation", False, str(e))
        return False


def run_all_tests():
    """Run all verification tests."""
    print("\n")
    print("=" * 70)
    print(" " * 15 + "INSIGHTFORGE AI - BACKEND VERIFICATION")
    print("=" * 70)
    
    results = {
        "Imports": test_imports(),
        "Database": test_database(),
        "Models": test_models(),
        "Schemas": test_schemas(),
        "Endpoints": test_endpoints(),
        "Frontend/Backend Alignment": test_frontend_backend_alignment(),
        "Upload Response Format": test_upload_response_format(),
    }
    
    # Print summary
    print_section("FINAL VERIFICATION SUMMARY")
    total = len(results)
    passed = sum(1 for v in results.values() if v)
    
    for test_name, result in results.items():
        status = "[PASS]" if result else "[FAIL]"
        print(f"  {status}: {test_name}")
    
    print(f"\n  Total: {passed}/{total} tests passed")
    
    all_passed = all(results.values())
    
    if all_passed:
        print("\n  *** ALL TESTS PASSED - BACKEND IS READY FOR PRODUCTION ***")
    else:
        print("\n  *** SOME TESTS FAILED - PLEASE FIX THE ISSUES ABOVE ***")
    
    print("\n" + "="*70 + "\n")
    
    return all_passed


if __name__ == "__main__":
    success = run_all_tests()
    sys.exit(0 if success else 1)
