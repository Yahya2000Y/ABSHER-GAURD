from sqlalchemy import create_engine, Column, Integer, String, DateTime, Boolean, Text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from datetime import datetime

SQLALCHEMY_DATABASE_URL = "sqlite:///./absher_guard.db"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()


class PhishingMessage(Base):
    """Store detected phishing messages for analytics"""
    __tablename__ = "phishing_messages"

    id = Column(Integer, primary_key=True, index=True)
    message_content = Column(Text, nullable=False)
    sender_number = Column(String(20), nullable=True)
    extracted_link = Column(String(500), nullable=True)
    is_phishing = Column(Boolean, default=True)
    detected_at = Column(DateTime, default=datetime.utcnow)
    report_submitted = Column(Boolean, default=False)
    report_id = Column(String(50), nullable=True)

    # Analysis details (stored but not shown to user)
    confidence_score = Column(Integer, nullable=True)
    threat_indicators = Column(Text, nullable=True)  # JSON string


class AnalysisHistory(Base):
    """Store all analysis requests for dashboard"""
    __tablename__ = "analysis_history"

    id = Column(Integer, primary_key=True, index=True)
    message_content = Column(Text, nullable=False)
    sender_number = Column(String(20), nullable=True)
    url = Column(String(500), nullable=True)
    classification = Column(String(20), nullable=False)  # "legitimate" or "phishing"
    analyzed_at = Column(DateTime, default=datetime.utcnow)


def init_db():
    """Initialize database tables"""
    Base.metadata.create_all(bind=engine)


def get_db():
    """Dependency for database sessions"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
