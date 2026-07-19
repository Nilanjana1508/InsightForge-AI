# COMPLETE EXECUTION GUIDE

## Copy-Paste Commands to Run Everything

### Option 1: Quick Start (Copy & Paste Everything)

#### Terminal 1 - Backend
```bash
cd backend
python seed_data.py
python -m uvicorn app.main:app --reload
```

#### Terminal 2 - Frontend
```bash
cd frontend
npm run dev
```

#### Then Open Browser
```
http://localhost:5173
```

---

### Option 2: Step-by-Step With Verification

#### Step 1: Verify Python is installed
```bash
python --version
```
Should output: `Python 3.8` or higher

#### Step 2: Navigate to backend
```bash
cd backend
```

#### Step 3: Install Python dependencies (if needed)
```bash
python -m pip install -r requirements.txt
```

#### Step 4: Initialize database
```bash
python seed_data.py
```

Expected output:
```
Deleted old database: ...
Dropped all existing tables
Created fresh database tables
Successfully seeded 4 sample sessions!
Verified: 4 sessions now in database
```

#### Step 5: Start backend server
```bash
python -m uvicorn app.main:app --reload
```

Expected output:
```
INFO:     Uvicorn running on http://0.0.0.0:8000
INFO:     Application startup complete
```

---

#### Step 6: Open NEW Terminal for Frontend

Press `Ctrl+Alt+T` (Linux/Mac) or open new Command Prompt/PowerShell window

```bash
cd frontend
```

#### Step 7: Check Node is installed
```bash
node --version
npm --version
```

Should output versions like `v16.0.0` and `8.0.0`

#### Step 8: Install dependencies (if needed)
```bash
npm install
```

#### Step 9: Start frontend
```bash
npm run dev
```

Expected output:
```
VITE v4.0.0 ready in ... ms
➜ Local:   http://localhost:5173/
➜ press q to quit
```

#### Step 10: Open browser
```
http://localhost:5173
```

You should see:
- Landing page with blue sidebar
- "Get Started" button
- "Login" button

Click "Login" to see the Dashboard with 4 sessions!

---

### Option 3: For Windows Users (Batch File)

Create `start.bat` in the project root:

```batch
@echo off
echo Starting InsightForge AI...
echo.
echo Starting Backend...
start cmd /k "cd backend && python seed_data.py && python -m uvicorn app.main:app --reload"
echo.
timeout /t 5 /nobreak
echo.
echo Starting Frontend...
start cmd /k "cd frontend && npm run dev"
echo.
echo.
echo Waiting for services to start...
timeout /t 5 /nobreak
echo.
echo Opening browser...
start http://localhost:5173
echo.
echo Done! The application should open automatically.
pause
```

Then just run:
```bash
start.bat
```

---

### Option 4: For Mac/Linux Users (Bash Script)

Create `start.sh` in the project root:

```bash
#!/bin/bash
echo "Starting InsightForge AI..."
echo ""

echo "Starting Backend..."
cd backend
python seed_data.py
python -m uvicorn app.main:app --reload &
BACKEND_PID=$!

sleep 5

echo ""
echo "Starting Frontend..."
cd ../frontend
npm run dev &
FRONTEND_PID=$!

sleep 5

echo ""
echo "Opening browser..."
open http://localhost:5173

wait
```

Then run:
```bash
chmod +x start.sh
./start.sh
```

---

## Testing the API Directly

### Check Backend is Running
```bash
curl http://localhost:8000/health
```

Expected response:
```json
{"status":"healthy"}
```

### Get All Sessions
```bash
curl http://localhost:8000/dashboard/sessions
```

Expected response:
```json
[
  {
    "id": 1,
    "project_name": "Customer Feedback Q1 2024",
    "analysis_type": "Sentiment Analysis",
    "priority": "High",
    "status": "completed",
    ...
  },
  ...
]
```

### View API Documentation
```
http://localhost:8000/docs
```

This opens an interactive Swagger UI where you can test all endpoints!

---

## Troubleshooting: Command-by-Command

### If Backend Won't Start

**Check if port 8000 is in use:**
```bash
# Windows
netstat -ano | findstr :8000

# Mac/Linux
lsof -i :8000
```

**Kill the process:**
```bash
# Windows
taskkill /PID <PID_NUMBER> /F

# Mac/Linux
kill -9 <PID>
```

**Then try starting backend again:**
```bash
cd backend
python -m uvicorn app.main:app --reload
```

### If Frontend Won't Start

**Clear npm cache:**
```bash
npm cache clean --force
```

**Reinstall dependencies:**
```bash
cd frontend
rm -r node_modules
npm install
npm run dev
```

### If Database is Locked

**Windows:**
```bash
taskkill /F /IM python.exe
cd backend
python seed_data.py
```

**Mac/Linux:**
```bash
pkill python
cd backend
python seed_data.py
```

### If Port 5173 is in Use

**Change the port:**
```bash
cd frontend
npm run dev -- --port 3000
```

Then open: http://localhost:3000

---

## Testing Each Feature

### Test Dashboard
1. Open http://localhost:5173
2. Click "Login"
3. Should see 4 sessions in a list
4. Should have no errors

### Test Session Details
1. Click on any session from dashboard
2. Should see full session details
3. Should show project name, status, etc.

### Test Navigation
1. From Insights page, click "Chat with AI"
2. Should go to chat page
3. Click "Back to Insights"
4. Should return to insights page

### Test Report
1. From Insights page, click "Generate Report"
2. Should go to report page
3. Click "Back to Insights"
4. Should return to insights page

---

## Files to Check if Something Goes Wrong

**Backend:**
- `backend/insightforge.db` - Should exist after running seed_data.py
- `backend/app/main.py` - Should start without errors
- `backend/app/api/routes/dashboard.py` - Should have sessions endpoint

**Frontend:**
- `frontend/src/App.tsx` - Should have all routes
- `frontend/src/pages/Dashboard.tsx` - Should call getSessions()
- `frontend/src/services/api.ts` - Should have getSessions() function

**Logs to Check:**
- Backend terminal - Should show `Uvicorn running on http://0.0.0.0:8000`
- Frontend terminal - Should show `Local: http://localhost:5173/`
- Browser console (F12) - Should have no red errors

---

## Performance Check

**Backend Response Time:**
```bash
curl -w "Total: %{time_total}s\n" http://localhost:8000/dashboard/sessions
```

Should be < 100ms

**Frontend Build Time:**
```bash
cd frontend
npm run build
```

Should be < 30 seconds

---

## One-Line Commands (For Experts)

### Start Both Simultaneously
```bash
# PowerShell
Start-Process { cd backend; python seed_data.py; python -m uvicorn app.main:app --reload } -WindowStyle Normal
Start-Process { cd frontend; npm run dev } -WindowStyle Normal
Start-Process http://localhost:5173
```

### Quick Reset Everything
```bash
cd backend
del insightforge.db /q 2>nul
python seed_data.py
```

---

## Success Indicators

After running all commands, you should see:

✅ Backend terminal shows: `Application startup complete`
✅ Frontend terminal shows: `Local: http://localhost:5173/`
✅ Browser shows: InsightForge AI landing page
✅ Click "Login" shows: Dashboard with 4 sessions
✅ No red errors in browser console (F12)

---

## That's It!

You now have a complete, working InsightForge AI application running locally!

For more information, see:
- `QUICK_START_GUIDE.md` - User-friendly guide
- `FIX_COMPLETE_GUIDE.md` - Detailed technical guide
- `FINAL_FIX_SUMMARY.md` - What was fixed
- `VERIFICATION_COMPLETE.md` - Full verification
