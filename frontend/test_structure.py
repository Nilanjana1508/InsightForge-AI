"""
Frontend application structure and routing verification.
Checks that all pages exist and are properly connected.
"""

import os
import sys
import re
from pathlib import Path

def check_frontend_structure():
    """Verify frontend has all required files and structure."""
    print()
    print("=" * 70)
    print("FRONTEND STRUCTURE VERIFICATION")
    print("=" * 70)
    print()
    
    base_path = Path(__file__).parent.parent / "frontend"
    
    required_files = {
        "pages": [
            "Home.tsx",
            "Login.tsx",
            "Signup.tsx",
            "Dashboard.tsx",
            "Upload.tsx",
            "Insights.tsx",
            "Chat.tsx",
            "Report.tsx",
        ],
        "components": [
            "Navbar.tsx",
            "Hero.tsx",
            "CTA.tsx",
            "Features.tsx",
            "DashboardHeader.tsx",
            "DashboardSidebar.tsx",
            "QuickActions.tsx",
            "SummaryCards.tsx",
        ],
        "services": [
            "api.ts",
        ]
    }
    
    # Check App.tsx and main entry
    core_files = [
        ("src", "App.tsx"),
        ("src", "main.tsx"),
        (".", "package.json"),
        (".", "vite.config.ts"),
    ]
    
    passed = 0
    failed = 0
    
    print("Checking Core Files:")
    print("-" * 70)
    for dir_path, filename in core_files:
        full_path = base_path / dir_path / filename
        if full_path.exists():
            print(f"  [OK] {dir_path}/{filename}")
            passed += 1
        else:
            print(f"  [FAIL] {dir_path}/{filename} - NOT FOUND")
            failed += 1
    print()
    
    for dir_type, files in required_files.items():
        print(f"Checking {dir_type.title()}:")
        print("-" * 70)
        for filename in files:
            full_path = base_path / "src" / dir_type / filename
            if full_path.exists():
                print(f"  [OK] src/{dir_type}/{filename}")
                passed += 1
            else:
                print(f"  [FAIL] src/{dir_type}/{filename} - NOT FOUND")
                failed += 1
        print()
    
    return passed, failed

def check_routes():
    """Check that all routes are defined in App.tsx."""
    print("Checking Routes in App.tsx:")
    print("-" * 70)
    
    app_tsx_path = Path(__file__).parent.parent / "frontend" / "src" / "App.tsx"
    
    if not app_tsx_path.exists():
        print("  [FAIL] App.tsx not found!")
        return False
    
    with open(app_tsx_path, 'r') as f:
        content = f.read()
    
    required_routes = [
        ("/", "Home"),
        ("/login", "Login"),
        ("/signup", "Signup"),
        ("/dashboard", "Dashboard"),
        ("/upload", "Upload"),
        ("/session/:id", "Insights"),
        ("/chat/:id", "Chat"),
        ("/report/:id", "Report"),
    ]
    
    passed = 0
    failed = 0
    
    for route_path, component_name in required_routes:
        if f'path="{route_path}"' in content or f"path='{route_path}'" in content:
            print(f"  [OK] {route_path} -> {component_name}")
            passed += 1
        else:
            print(f"  [FAIL] {route_path} -> {component_name} - NOT FOUND")
            failed += 1
    
    print()
    return passed, failed

def check_api_integration():
    """Check API service file."""
    print("Checking API Integration:")
    print("-" * 70)
    
    api_path = Path(__file__).parent.parent / "frontend" / "src" / "services" / "api.ts"
    
    if not api_path.exists():
        print("  [FAIL] api.ts not found!")
        return 0, 1
    
    with open(api_path, 'r') as f:
        content = f.read()
    
    required_functions = [
        "createSession",
        "uploadFile",
        "runAnalysis",
        "getSessions",
        "getSession",
        "askQuestion",
        "generateReport",
    ]
    
    passed = 0
    failed = 0
    
    for func_name in required_functions:
        if f"export async function {func_name}" in content:
            print(f"  [OK] {func_name}()")
            passed += 1
        else:
            print(f"  [FAIL] {func_name}() - NOT FOUND")
            failed += 1
    
    print()
    return passed, failed

def check_typescript_compilation():
    """Check if TypeScript compiles without errors."""
    print("Checking TypeScript Compilation:")
    print("-" * 70)
    
    import subprocess
    
    frontend_path = Path(__file__).parent.parent / "frontend"
    
    try:
        result = subprocess.run(
            ["npx", "tsc", "--noEmit"],
            cwd=str(frontend_path),
            capture_output=True,
            text=True,
            timeout=30
        )
        
        if result.returncode == 0:
            print("  [OK] TypeScript compilation successful (0 errors)")
            print()
            return 1, 0
        else:
            print(f"  [FAIL] TypeScript compilation failed")
            if result.stdout:
                print("  Output:", result.stdout[:200])
            print()
            return 0, 1
    except Exception as e:
        print(f"  [FAIL] Could not run TypeScript compiler: {str(e)[:100]}")
        print()
        return 0, 1

def main():
    """Run all frontend checks."""
    total_passed = 0
    total_failed = 0
    
    # Check structure
    p, f = check_frontend_structure()
    total_passed += p
    total_failed += f
    
    # Check routes
    p, f = check_routes()
    total_passed += p
    total_failed += f
    
    # Check API
    p, f = check_api_integration()
    total_passed += p
    total_failed += f
    
    # Check TypeScript
    p, f = check_typescript_compilation()
    total_passed += p
    total_failed += f
    
    # Summary
    print("=" * 70)
    print("FRONTEND VERIFICATION SUMMARY")
    print("=" * 70)
    print(f"Passed: {total_passed}")
    print(f"Failed: {total_failed}")
    print(f"Total:  {total_passed + total_failed}")
    print()
    
    if total_failed == 0:
        print("RESULT: FRONTEND IS READY!")
        print()
        print("Start with: npm run dev")
        return True
    else:
        print(f"RESULT: {total_failed} issue(s) found")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
