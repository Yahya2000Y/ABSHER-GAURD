"""
Absher Guard - FastAPI Backend
Main application with all API endpoints
"""

from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from sqlalchemy.orm import Session
import json

from database import init_db, get_db, PhishingMessage, AnalysisHistory
from analysis_engine import analyzer
from auto_report import report_system

# Initialize FastAPI app
app = FastAPI(
    title="Absher Guard API",
    description="AI-Powered Phishing Detection for Saudi SMS",
    version="1.0.0"
)

# CORS middleware (allow frontend to connect)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize database on startup
@app.on_event("startup")
def startup_event():
    init_db()
    print("[OK] Database initialized")
    print("[OK] Absher Guard API is running")


# Request/Response Models
class AnalyzeRequest(BaseModel):
    text: str
    sender: Optional[str] = None
    url: Optional[str] = None


class AnalyzeResponse(BaseModel):
    classification: str  # "legitimate" or "phishing"
    confidence: int  # Overall confidence (0-100)
    recommendation: str
    extracted_url: Optional[str]
    sender: Optional[str]
    report: Optional[dict] = None  # Auto-report details if phishing

    # AI-specific fields
    ai_confidence: Optional[int] = None  # AI model confidence (0-100)
    rule_confidence: Optional[int] = None  # Rule-based confidence (0-100)
    ai_method: Optional[str] = None  # AI model description
    ai_enabled: bool = False  # Whether AI is enabled
    explanation: Optional[dict] = None  # Explainable AI
    performance: Optional[dict] = None  # Performance metrics
    indicators: Optional[list] = None  # Detection indicators


class DashboardStats(BaseModel):
    total_analyzed: int
    phishing_detected: int
    legitimate_messages: int
    reports_submitted: int
    detection_rate: float
    top_malicious_domains: list
    recent_threats: list


# Root endpoint
@app.get("/")
def root():
    return {
        "service": "Absher Guard API",
        "version": "1.0.0",
        "status": "running",
        "description": "AI-Powered Phishing Detection for Saudi SMS"
    }


# Health check
@app.get("/health")
def health_check():
    return {"status": "healthy", "timestamp": datetime.utcnow().isoformat()}


# Main analysis endpoint
@app.post("/api/v1/analyze", response_model=AnalyzeResponse)
def analyze_sms(request: AnalyzeRequest, db: Session = Depends(get_db)):
    """
    Analyze SMS message for phishing

    - Binary classification: "legitimate" or "phishing"
    - Automatic report submission if phishing detected
    - Stores result in database for analytics
    """

    try:
        # Run analysis
        result = analyzer.analyze_message(
            text=request.text,
            url=request.url,
            sender=request.sender
        )

        classification = result["classification"]
        extracted_url = result["extracted_url"]
        indicators = result["indicators"]
        confidence = result["confidence"]  # Internal only

        # Store in analysis history (all messages)
        history_entry = AnalysisHistory(
            message_content=request.text,
            sender_number=request.sender,
            url=extracted_url,
            classification=classification,
            analyzed_at=datetime.utcnow()
        )
        db.add(history_entry)

        # If phishing detected: store + auto-report
        report_details = None
        if classification == "phishing":
            # Store phishing message
            phishing_entry = PhishingMessage(
                message_content=request.text,
                sender_number=request.sender,
                extracted_link=extracted_url,
                is_phishing=True,
                detected_at=datetime.utcnow(),
                confidence_score=confidence,
                threat_indicators=json.dumps(indicators),
                report_submitted=False
            )
            db.add(phishing_entry)
            db.commit()

            # Auto-submit report (NO BUTTON PRESS NEEDED)
            report_result = report_system.submit_report(
                message_content=request.text,
                sender_number=request.sender,
                suspicious_link=extracted_url,
                classification=classification
            )

            if report_result["report_submitted"]:
                # Update database with report ID
                phishing_entry.report_submitted = True
                phishing_entry.report_id = report_result["report_id"]
                db.commit()

                report_details = {
                    "submitted": True,
                    "report_id": report_result["report_id"],
                    "confirmation_ar": report_result["confirmation_message_ar"],
                    "confirmation_en": report_result["confirmation_message_en"]
                }

        db.commit()

        return AnalyzeResponse(
            classification=classification,
            confidence=result["confidence"],
            recommendation=result["recommendation"],
            extracted_url=extracted_url,
            sender=request.sender,
            report=report_details,

            # AI-specific fields
            ai_confidence=result.get("ai_confidence"),
            rule_confidence=result.get("rule_confidence"),
            ai_method=result.get("ai_method"),
            ai_enabled=result.get("ai_enabled", False),
            explanation=result.get("explanation"),
            performance=result.get("performance"),
            indicators=indicators
        )

    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Analysis failed: {str(e)}")


# Dashboard statistics endpoint
@app.get("/api/v1/dashboard/stats", response_model=DashboardStats)
def get_dashboard_stats(db: Session = Depends(get_db)):
    """
    Get statistics for dashboard
    - Total messages analyzed
    - Phishing detected count
    - Top malicious domains
    - Recent threats
    """

    try:
        # Total analyzed
        total_analyzed = db.query(AnalysisHistory).count()

        # Phishing vs legitimate
        phishing_count = db.query(AnalysisHistory).filter(
            AnalysisHistory.classification == "phishing"
        ).count()

        legitimate_count = total_analyzed - phishing_count

        # Detection rate
        detection_rate = (phishing_count / total_analyzed * 100) if total_analyzed > 0 else 0

        # Reports submitted
        reports_submitted = db.query(PhishingMessage).filter(
            PhishingMessage.report_submitted == True
        ).count()

        # Top malicious domains
        phishing_messages = db.query(PhishingMessage).filter(
            PhishingMessage.extracted_link.isnot(None)
        ).all()

        domain_counts = {}
        for msg in phishing_messages:
            if msg.extracted_link:
                try:
                    from urllib.parse import urlparse
                    domain = urlparse(msg.extracted_link).netloc
                    domain_counts[domain] = domain_counts.get(domain, 0) + 1
                except:
                    pass

        top_domains = sorted(
            [{"domain": k, "count": v} for k, v in domain_counts.items()],
            key=lambda x: x["count"],
            reverse=True
        )[:5]

        # Recent threats (last 10)
        recent_threats = db.query(PhishingMessage).order_by(
            PhishingMessage.detected_at.desc()
        ).limit(10).all()

        recent_threats_list = [
            {
                "id": threat.id,
                "message_preview": threat.message_content[:100] + "..." if len(threat.message_content) > 100 else threat.message_content,
                "sender": threat.sender_number or "Unknown",
                "link": threat.extracted_link,
                "detected_at": threat.detected_at.isoformat(),
                "report_submitted": threat.report_submitted
            }
            for threat in recent_threats
        ]

        return DashboardStats(
            total_analyzed=total_analyzed,
            phishing_detected=phishing_count,
            legitimate_messages=legitimate_count,
            reports_submitted=reports_submitted,
            detection_rate=round(detection_rate, 2),
            top_malicious_domains=top_domains,
            recent_threats=recent_threats_list
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to get stats: {str(e)}")


# Get all phishing messages (for admin/judges)
@app.get("/api/v1/phishing/all")
def get_all_phishing(db: Session = Depends(get_db)):
    """Get all detected phishing messages"""

    try:
        messages = db.query(PhishingMessage).order_by(
            PhishingMessage.detected_at.desc()
        ).all()

        return {
            "total": len(messages),
            "messages": [
                {
                    "id": msg.id,
                    "content": msg.message_content,
                    "sender": msg.sender_number,
                    "link": msg.extracted_link,
                    "detected_at": msg.detected_at.isoformat(),
                    "report_submitted": msg.report_submitted,
                    "report_id": msg.report_id
                }
                for msg in messages
            ]
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# Get report statistics
@app.get("/api/v1/reports/stats")
def get_report_stats():
    """Get statistics about submitted reports"""
    return report_system.get_report_statistics()


# Testing endpoint - Get sample messages
@app.get("/api/v1/samples")
def get_samples():
    """
    Get sample messages for testing/demo
    Returns 5 phishing and 5 legitimate examples
    """
    from saudi_dataset import PHISHING_SAMPLES, LEGITIMATE_SAMPLES

    return {
        "phishing_samples": PHISHING_SAMPLES[:5],
        "legitimate_samples": LEGITIMATE_SAMPLES[:5]
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
