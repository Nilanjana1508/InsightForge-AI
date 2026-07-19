"""
Complete verification and testing suite for InsightForge AI
"""

import os
import sys
from pathlib import Path

def get_base_path():
    """Get the base project directory."""
    # Script is in the root of the project
    return Path(__file__).absolute().parent

def verify_files():
    """Verify all required files exist."""
    print()
    print("=" * 80)
    print("INSIGHTFORGE AI - COMPREHENSIVE VERIFICATION")
    print("=" * 80)
    print()
    
    print("PART 1: FILE STRUCTURE VERIFICATION")
    print("-" * 80)
    
    base = get_base_path()
    
    # Define all required files
    required = {
        "Backend Core": [
            ("backend", "app", "main.py"),
            ("backend", "app", "database.py"),
            ("backend", "app", "config.py"),
            ("backend", "seed_data.py"),
        ],
        "Backend Models": [
            ("backend", "app", "models", "session.py"),
            ("backend", "app", "models", "document.py"),
        ],
        "Backend Routes": [
            ("backend", "app", "api", "routes", "session.py"),
            ("backend", "app", "api", "routes", "upload.py"),
            ("backend", "app", "api", "routes", "analysis.py"),
            ("backend", "app", "api", "routes", "dashboard.py"),
        ],
        "Frontend Pages": [
            ("frontend", "src", "pages", "Home.tsx"),
            ("frontend", "src", "pages", "Dashboard.tsx"),
            ("frontend", "src", "pages", "Insights.tsx"),
            ("frontend", "src", "pages", "Chat.tsx"),
        ],
    }
    
    total_found = 0
    total_missing = 0
    
    for category, files in required.items():
        print(f"\n{category}:")
        for parts in files:
            full_path = base.joinpath(*parts)
            rel_path = os.path.join(*parts)
            if full_path.exists():
                print(f"  [OK] {rel_path}")
                total_found += 1
            else:
                print(f"  [MISSING] {rel_path}")
                total_missing += 1
    
    print()
    print(f"Total Files: {total_found} found, {total_missing} missing")
    
    return total_missing == 0

def verify_code():
    """Verify code contains expected functions and routes."""
    print()
    print("PART 2: CODE VERIFICATION")
    print("-" * 80)
    
    base = get_base_path()
    issues = 0
    
    # Check backend main.py
    print("\nBackend Router Registration:")
    main_file = base / "backend" / "app" / "main.py"
    if main_file.exists():
        with open(main_file, encoding='utf-8') as f:
            main_content = f.read()
        
        if "include_router" in main_content:
            print(f"  [OK] Routers are included")
            if "session.router" in main_content:
                print(f"  [OK] Session router registered")
            if "dashboard.router" in main_content:
                print(f"  [OK] Dashboard router registered")
        else:
            print(f"  [WARNING] No routers found")
            issues += 1
    
    # Check frontend App.tsx
    print("\nFrontend Routes:")
    app_file = base / "frontend" / "src" / "App.tsx"
    if app_file.exists():
        with open(app_file, encoding='utf-8') as f:
            app_content = f.read()
        
        if "<Routes>" in app_content and "<Route" in app_content:
            print(f"  [OK] Routes are defined")
            if "Dashboard" in app_content:
                print(f"  [OK] Dashboard route exists")
            if "Insights" in app_content:
                print(f"  [OK] Insights route exists")
        else:
            print(f"  [WARNING] Routes not found")
            issues += 1
    
    # Check API functions
    print("\nAPI Functions:")
    api_file = base / "frontend" / "src" / "services" / "api.ts"
    if api_file.exists():
        with open(api_file, encoding='utf-8') as f:
            api_content = f.read()
        
        api_functions = [
            "getSessions",
            "uploadFile",
            "runAnalysis",
        ]
        
        for func in api_functions:
            if f"export async function {func}" in api_content or f"function {func}" in api_content:
                print(f"  [OK] {func}() exists")
            else:
                print(f"  [WARNING] {func}() not found")
    
    print()
    print(f"Code Issues Found: {issues}")
    
    return issues == 0

def verify_database():
    """Verify database exists."""
    print()
    print("PART 3: DATABASE VERIFICATION")
    print("-" * 80)
    
    base = get_base_path()
    db_file = base / "backend" / "insightforge.db"
    
    print("\nDatabase Status:")
    if db_file.exists():
        size_mb = db_file.stat().st_size / (1024 * 1024)
        print(f"  [OK] Database file exists")
        print(f"      Size: {size_mb:.2f} MB")
        print(f"      Location: {db_file}")
        return True
    else:
        print(f"  [NOT YET CREATED] Database file not found")
        print(f"  To create: python backend/seed_data.py")
        return False

def generate_instructions():
    """Generate quick start instructions."""
    print()
    print("=" * 80)
    print("QUICK START INSTRUCTIONS")
    print("=" * 80)
    print()
    
    print("Step 1: Initialize Database")
    print("  cd backend")
    print("  python seed_data.py")
    print()
    
    print("Step 2: Start Backend (Terminal 1)")
    print("  cd backend")
    print("  python -m uvicorn app.main:app --reload")
    print()
    
    print("Step 3: Start Frontend (Terminal 2)")
    print("  cd frontend")
    print("  npm run dev")
    print()
    
    print("Step 4: Open Browser")
    print("  http://localhost:5173")
    print()
    
    print("Step 5: Test Application")
    print("  1. Click 'Login' to see dashboard")
    print("  2. Click on a session to view details")
    print("  3. Click 'Chat with AI' for chat interface")
    print("  4. Click 'Generate Report' for reports")
    print()

def main():
    """Run complete verification."""
    print()
    
    # Run all checks
    files_ok = verify_files()
    code_ok = verify_code()
    db_ok = verify_database()
    
    # Summary
    print()
    print("=" * 80)
    print("VERIFICATION SUMMARY")
    print("=" * 80)
    print()
    
    print(f"File Structure:  {'PASS' if files_ok else 'FAIL'}")
    print(f"Code Structure:  {'PASS' if code_ok else 'FAIL'}")
    print(f"Database:        {'READY' if db_ok else 'NEEDS INIT'}")
    print()
    
    if files_ok and code_ok:
        print("RESULT: APPLICATION READY FOR TESTING")
        print()
        if not db_ok:
            print("NOTE: Run 'python backend/seed_data.py' to initialize database")
            print()
        generate_instructions()
        return True
    else:
        print("RESULT: STRUCTURE VERIFICATION FAILED")
        print()
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
