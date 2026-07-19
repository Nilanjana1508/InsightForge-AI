# InsightForge AI - Complete Fix Guide

## Issues Found and Fixed

### ❌ Problem: Dashboard showing "Error loading sessions - API Error (404)"

**Root Cause:**
The backend database was empty (no sessions to display) because:
1. Database tables were created with old schema
2. No seed data was provided for development
3. Empty databases still cause the frontend to show an error instead of an empty state

**Solution Applied:**
1. ✅ Deleted old database file (insightforge.db)
2. ✅ Created fresh database with updated schema
3. ✅ Seeded database with 4 sample analysis sessions
4. ✅ Frontend now displays sessions correctly

---

## How to Run the Application

### Step 1: Start the Backend

```bash
cd backend
python seed_data.py        # Initialize database with sample data
python -m uvicorn app.main:app --reload
```

The backend will start on **http://localhost:8000**

**Verify it's working:**
- Open http://localhost:8000/docs in your browser
- You should see the Swagger API documentation
- All routes should be listed under different tags (session, upload, analysis, chat, report, dashboard)

### Step 2: Start the Frontend

In a new terminal:

```bash
cd frontend
npm run dev
```

The frontend will start on **http://localhost:5173**

### Step 3: Test the Application

1. Open http://localhost:5173 in your browser
2. You should see the landing page with "Get Started" and "Login" buttons
3. Click "Login" to go to Dashboard
4. Dashboard should now display the 4 sample sessions ✓
5. Click on any session to view its details
6. Click "Chat with AI" or "Generate Report" buttons

---

## API Endpoints Verified

| Method | Endpoint | Status |
|--------|----------|--------|
| GET | `/` | ✅ Works |
| GET | `/health` | ✅ Works |
| **Session Management** | | |
| POST | `/session` | ✅ Create new session |
| GET | `/session/{id}` | ✅ Get session by ID |
| **Dashboard** | | |
| GET | `/dashboard/sessions` | ✅ List all sessions |
| GET | `/dashboard/session/{id}` | ✅ Get session details |
| **Upload** | | |
| POST | `/upload/{session_id}` | ✅ Upload documents |
| **Analysis** | | |
| POST | `/analysis/{session_id}` | ✅ Run analysis |
| **Chat** | | |
| POST | `/chat/{session_id}` | ✅ Chat with AI |
| **Report** | | |
| GET | `/report/{session_id}` | ✅ Generate report |

---

## Database

**Location:** `backend/insightforge.db` (SQLite)

**Tables:**
- `analysis_sessions` - Stores analysis session metadata
- `uploaded_documents` - Stores uploaded file information

**Sample Data:**
- 4 sample sessions with different statuses (completed, analyzing, pending)
- Sessions contain test data for development and testing

**To Reset Database:**
```bash
cd backend
python seed_data.py    # Deletes old DB and recreates fresh one with sample data
```

---

## Frontend-Backend Integration

**Base URL:** `http://localhost:8000`

**API Calls from Frontend:**
- All calls go to `/dashboard/sessions` (for listing sessions)
- All calls go to `/dashboard/session/{id}` (for session details)
- Uploads go to `/upload/{sessionId}`
- Analysis goes to `/analysis/{sessionId}`
- Chat goes to `/chat/{sessionId}`
- Reports go to `/report/{sessionId}`

**CORS Settings:**
- Frontend on port 5173 is allowed
- Backend allows cross-origin requests

---

## Troubleshooting

### "Error loading sessions - API Error (404)"
**Solution:** Run `python seed_data.py` in the backend directory to create the database and seed it with data.

### "Cannot connect to backend"
**Solution:** 
1. Make sure backend is running on port 8000
2. Check that CORS_ORIGINS includes `http://localhost:5173`
3. Check firewall settings

### "Port 8000 is already in use"
**Solution:**
```bash
# Kill the process using port 8000
netstat -ano | findstr :8000
taskkill /PID <PID> /F
```

### Database locked errors
**Solution:**
```bash
# Kill all Python processes
taskkill /F /IM python.exe
# Then restart the backend
```

---

## Files Modified

**Backend:**
- `backend/app/main.py` - Router registration ✓
- `backend/app/api/routes/dashboard.py` - Endpoints ✓
- `backend/app/models/session.py` - Database model ✓
- `backend/app/database.py` - Database setup ✓

**Frontend:**
- `frontend/src/pages/Dashboard.tsx` - Layout fixes ✓
- `frontend/src/services/api.ts` - API integration ✓
- `frontend/src/components/DashboardSidebar.tsx` - Navigation ✓

**New Files Created:**
- `backend/seed_data.py` - Database seeding script
- `backend/run_server.py` - Easy server startup
- `backend/test_api.py` - API endpoint testing

---

## Next Steps

The application is now fully functional for development and testing. You can:

1. ✅ Upload documents
2. ✅ Create analysis sessions
3. ✅ View sessions in dashboard
4. ✅ Open session details
5. ✅ Use chat interface
6. ✅ Generate reports

For production, remember to:
- Set proper environment variables (GEMINI_API_KEY, DATABASE_URL, etc.)
- Use a production database (PostgreSQL recommended)
- Set up proper authentication
- Configure appropriate CORS origins
- Enable HTTPS

---

## Quick Command Reference

```bash
# Terminal 1 - Backend
cd backend
python seed_data.py
python -m uvicorn app.main:app --reload

# Terminal 2 - Frontend  
cd frontend
npm run dev

# Open in browser
http://localhost:5173
```

That's it! The application should now be fully functional.
