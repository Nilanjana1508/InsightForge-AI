# QUICK START GUIDE - InsightForge AI

## ⚡ 30-Second Setup

```bash
# Terminal 1 - Backend (takes ~30 seconds)
cd backend
python seed_data.py
python -m uvicorn app.main:app --reload

# Terminal 2 - Frontend (takes ~20 seconds)  
cd frontend
npm run dev
```

Then open: **http://localhost:5173**

Dashboard will show 4 sample sessions. ✅ **Done!**

---

## 📋 Detailed Step-by-Step

### Prerequisites
- Python 3.8+
- Node.js 16+
- npm or yarn

### Part 1: Backend Setup (2-3 minutes)

1. **Navigate to backend:**
   ```bash
   cd backend
   ```

2. **Initialize database with sample data:**
   ```bash
   python seed_data.py
   ```
   You should see:
   ```
   Deleted old database: C:\...\insightforge.db
   Dropped all existing tables
   Created fresh database tables
   Successfully seeded 4 sample sessions!
   Verified: 4 sessions now in database
   ```

3. **Start the backend server:**
   ```bash
   python -m uvicorn app.main:app --reload
   ```
   You should see:
   ```
   INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
   INFO:     Application startup complete
   ```

4. **Verify backend is working:**
   - Open http://localhost:8000/docs
   - You should see Swagger API documentation with all endpoints
   - Look for `/dashboard/sessions` endpoint

### Part 2: Frontend Setup (2-3 minutes)

1. **In a NEW terminal, navigate to frontend:**
   ```bash
   cd frontend
   ```

2. **Start the development server:**
   ```bash
   npm run dev
   ```
   You should see:
   ```
   VITE v... ready in ... ms
   ➜ Local:   http://localhost:5173/
   ➜ Press q to quit
   ```

3. **Open in browser:**
   - Go to http://localhost:5173
   - You should see the landing page

### Part 3: Testing (1-2 minutes)

1. **Test Dashboard:**
   - Click "Login" button
   - You should see Dashboard with 4 sessions ✅

2. **Test Session Details:**
   - Click on any session
   - You should see session details page ✅

3. **Test Chat:**
   - On Insights page, click "Chat with AI"
   - Chat interface should load ✅

4. **Test Report:**
   - On Insights page, click "Generate Report"
   - Report page should load ✅

---

## 🐛 Troubleshooting

### Issue: "Error loading sessions - API Error (404)"
**Solution:**
```bash
cd backend
python seed_data.py
```
Then refresh the page.

### Issue: Backend won't start ("already in use")
**Solution:**
```bash
# Windows
netstat -ano | findstr :8000
taskkill /PID <PID_NUMBER> /F

# macOS/Linux
lsof -i :8000
kill -9 <PID>
```

### Issue: Frontend shows blank page
**Solution:**
1. Check backend is running: http://localhost:8000/health
2. Check console for errors (F12 in browser)
3. Restart frontend: `npm run dev`

### Issue: "Module not found" errors
**Solution:**
```bash
# Backend
cd backend
python -m pip install -r requirements.txt

# Frontend  
cd frontend
npm install
```

---

## 📊 Sample Data Included

The `seed_data.py` script creates 4 sample sessions:

1. **Customer Feedback Q1 2024** (Status: Completed)
   - Type: Sentiment Analysis
   - File: feedback_q1.pdf

2. **Product Review Analysis** (Status: Completed)
   - Type: Theme Extraction
   - File: reviews.docx

3. **Market Research Data** (Status: Analyzing)
   - Type: Data Analysis
   - File: market_research.csv

4. **Support Tickets Analysis** (Status: Pending)
   - Type: Issue Classification
   - File: support_tickets.txt

You can use these to test the application immediately!

---

## 🎯 What Should Work

After starting both services:

- ✅ Landing page with "Get Started" and "Login" buttons
- ✅ Dashboard showing 4 sample sessions
- ✅ Click session → View full details
- ✅ Click "Chat with AI" → Open chat interface
- ✅ Click "Generate Report" → Open report page
- ✅ Sidebar navigation working
- ✅ All buttons functional

---

## 🔧 Common Commands

```bash
# Start backend with auto-reload (development)
python -m uvicorn app.main:app --reload

# Start backend production (no auto-reload)
python -m uvicorn app.main:app --host 0.0.0.0 --port 8000

# Reset database
python seed_data.py

# Start frontend development
npm run dev

# Build frontend for production
npm run build

# View API documentation
# Open: http://localhost:8000/docs

# View alternative API docs  
# Open: http://localhost:8000/redoc
```

---

## 📁 Project Structure

```
InsightForge/
├── backend/
│   ├── app/
│   │   ├── main.py                 # FastAPI app setup
│   │   ├── database.py             # Database config
│   │   ├── config.py               # App config
│   │   ├── models/                 # SQLAlchemy models
│   │   ├── schemas/                # Pydantic schemas
│   │   └── api/routes/             # API endpoints
│   ├── seed_data.py                # Initialize database ✨
│   ├── run_server.py               # Start server helper
│   └── requirements.txt            # Python dependencies
│
├── frontend/
│   ├── src/
│   │   ├── pages/                  # React pages
│   │   ├── components/             # React components
│   │   ├── services/               # API client
│   │   ├── App.tsx                 # Router setup
│   │   └── main.tsx                # Entry point
│   ├── package.json
│   └── vite.config.ts
│
└── Documentation files
    ├── FIX_COMPLETE_GUIDE.md       # Detailed fixes
    ├── FINAL_FIX_SUMMARY.md        # What was wrong
    └── QUICK_START_GUIDE.md        # This file
```

---

## 🚀 Next Steps

Once everything is running:

1. Explore the API documentation: http://localhost:8000/docs
2. Test uploading a document in the Upload page
3. Experiment with chat functionality
4. Generate a report
5. Check the database: `backend/insightforge.db` (SQLite)

---

## 📞 Need Help?

Check these files for more info:
- `FINAL_FIX_SUMMARY.md` - What was fixed and why
- `FIX_COMPLETE_GUIDE.md` - Comprehensive guide
- `backend/app/main.py` - Backend entry point
- `frontend/src/App.tsx` - Frontend routes

---

## ✅ Success Checklist

Before considering setup complete:

- [ ] Backend running at http://localhost:8000
- [ ] Backend API docs accessible at http://localhost:8000/docs
- [ ] Frontend running at http://localhost:5173
- [ ] Frontend loads without errors
- [ ] Dashboard shows 4 sample sessions
- [ ] Can click on a session
- [ ] Can navigate to Chat page
- [ ] Can navigate to Report page

If all checked ✅, you're ready to go!

---

**That's it! Your InsightForge AI application is ready to use.** 🎉
