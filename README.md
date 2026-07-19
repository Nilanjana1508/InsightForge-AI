# InsightForge AI

InsightForge AI is an AI-powered document intelligence platform that transforms unstructured customer feedback into actionable product insights. It enables users to upload documents containing surveys, reviews, interviews, support tickets, or product feedback and automatically generates summaries, sentiment analysis, key themes, feature requests, user personas, and business recommendations using Google's Gemini AI.

---

## Features

- Secure user authentication
- Upload PDF, DOCX, and TXT documents
- Automatic text extraction
- AI-powered document analysis using Google Gemini
- Interactive analytics dashboard
- AI chat interface for asking questions about analyzed documents
- Comprehensive report generation
- Session-based document management
- Responsive modern user interface

---

## Demo Workflow

1. User signs up or logs in.
2. Upload a document containing customer feedback.
3. InsightForge extracts the document text.
4. Gemini AI analyzes the content.
5. The application generates:
   - Executive summary
   - Sentiment distribution
   - Key themes
   - Pain points
   - User personas
   - Feature requests
   - Actionable recommendations
6. Users can further explore the results through an AI-powered chat interface or generate detailed reports.

---

## Tech Stack

### Frontend

- React
- TypeScript
- Vite
- Tailwind CSS
- React Router

### Backend

- FastAPI
- SQLAlchemy
- SQLite
- Python

### AI & NLP

- Google Gemini API
- Custom Prompt Engineering

### Document Processing

- PyPDF
- python-docx

---

## Project Structure

```
InsightForge/
│
├── frontend/
│   ├── src/
│   ├── public/
│   └── package.json
│
├── backend/
│   ├── app/
│   │   ├── routers/
│   │   ├── services/
│   │   ├── models/
│   │   ├── schemas/
│   │   └── database/
│   ├── uploads/
│   └── requirements.txt
│
└── README.md
```

---

## Installation

### Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/InsightForge-AI.git

cd InsightForge-AI
```

---

### Backend Setup

Create a virtual environment.

```bash
python -m venv venv
```

Activate it.

Windows

```bash
venv\Scripts\activate
```

Linux / macOS

```bash
source venv/bin/activate
```

Install dependencies.

```bash
pip install -r backend/requirements.txt
```

Create a `.env` file inside the backend directory.

```env
GEMINI_API_KEY=YOUR_API_KEY
GEMINI_MODEL=gemini-2.5-flash
```

Run the backend.

```bash
cd backend

uvicorn app.main:app --reload
```

---

### Frontend Setup

```bash
cd frontend

npm install

npm run dev
```

---

## Supported File Formats

- PDF
- DOCX
- TXT

---

## Example Use Cases

- Customer Survey Analysis
- Product Feedback Analysis
- User Interview Summaries
- Support Ticket Intelligence
- Market Research Reports
- Product Requirement Discovery

---

## Architecture

```
User
   │
   ▼
Frontend (React)
   │
   ▼
FastAPI Backend
   │
   ├── Authentication
   ├── File Upload
   ├── Text Extraction
   ├── AI Analysis
   ├── Chat
   └── Report Generation
          │
          ▼
     Google Gemini AI
```

---

## Screenshots

Add screenshots here after deployment.

Example:

```
screenshots/
    login.png
    dashboard.png
    upload.png
    insights.png
    report.png
    chat.png
```

---

## Future Improvements

- Retrieval-Augmented Generation (RAG)
- Chunk-based analysis for large documents
- OCR support for scanned PDFs
- Multi-language support
- Export reports as PDF
- Team collaboration
- Real-time analytics
- Vector database integration
- Advanced dashboard visualizations

---

## Environment Variables

Create a `.env` file.

```env
GEMINI_API_KEY=YOUR_API_KEY
GEMINI_MODEL=gemini-2.5-flash
```

---

## License

This project is released under the MIT License.

---

## Authors

Developed as part of a hackathon project focused on AI-powered product intelligence and document analytics.