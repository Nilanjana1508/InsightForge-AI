"""
Seed initial test data for development.
"""
import os
import sys

# Force fresh Python environment
if 'app' in sys.modules:
    del sys.modules['app']

# Delete old database first
db_file = os.path.join(os.path.dirname(__file__), 'insightforge.db')
if os.path.exists(db_file):
    os.remove(db_file)
    print(f"Deleted old database: {db_file}")

# Now import everything fresh
from app.database import SessionLocal, create_tables, engine, Base
from app.models.session import AnalysisSession
from app.models.document import UploadedDocument
from datetime import datetime, timedelta

def seed_database():
    """Add sample sessions to the database."""
    # Drop all existing tables
    Base.metadata.drop_all(bind=engine)
    print("Dropped all existing tables")
    
    # Create fresh tables
    Base.metadata.create_all(bind=engine)
    print("Created fresh database tables")
    
    db = SessionLocal()
    
    # Create sample sessions
    sessions = [
        AnalysisSession(
            project_name="Customer Feedback Q1 2024",
            description="Analysis of customer feedback from Q1 2024",
            analysis_type="Sentiment Analysis",
            priority="High",
            status="completed",
            uploaded_file_name="feedback_q1.pdf",
            uploaded_file_type="pdf",
            extracted_text="Sample customer feedback text...",
            analysis_result='{"summary": "Positive overall", "sentiment": {"positive": 75, "neutral": 20, "negative": 5}}',
            analysis_completed_at=datetime.utcnow() - timedelta(days=2),
        ),
        AnalysisSession(
            project_name="Product Review Analysis",
            description="Analysis of product reviews",
            analysis_type="Theme Extraction",
            priority="Medium",
            status="completed",
            uploaded_file_name="reviews.docx",
            uploaded_file_type="docx",
            extracted_text="Sample review text...",
            analysis_result='{"themes": ["quality", "price", "support"], "satisfaction": 4.5}',
            analysis_completed_at=datetime.utcnow() - timedelta(days=1),
        ),
        AnalysisSession(
            project_name="Market Research Data",
            description="Market research survey results",
            analysis_type="Data Analysis",
            priority="High",
            status="analyzing",
            uploaded_file_name="market_research.csv",
            uploaded_file_type="csv",
            extracted_text="Sample market data...",
        ),
        AnalysisSession(
            project_name="Support Tickets Analysis",
            description="Analysis of recent support tickets",
            analysis_type="Issue Classification",
            priority="Medium",
            status="pending",
            uploaded_file_name="support_tickets.txt",
            uploaded_file_type="txt",
        ),
    ]
    
    for session in sessions:
        db.add(session)
    
    db.commit()
    print(f"Successfully seeded {len(sessions)} sample sessions!")
    
    # Verify
    count = db.query(AnalysisSession).count()
    print(f"Verified: {count} sessions now in database")
    
    db.close()

if __name__ == "__main__":
    seed_database()
