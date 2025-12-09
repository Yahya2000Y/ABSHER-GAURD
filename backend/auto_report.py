"""
Automatic Report Submission System (Mock)
Generates reports to authorities when phishing is detected
"""

import uuid
from datetime import datetime
from typing import Dict, Optional


class AutoReportSystem:
    """
    Automatically submits reports to relevant authorities (demo mode)
    In production, this would integrate with 997 cybercrime hotline
    """

    def __init__(self):
        self.authority_endpoint = "997@cybercrime.gov.sa"  # Mock endpoint
        self.reports_submitted = []  # In-memory storage for demo

    def submit_report(
        self,
        message_content: str,
        sender_number: Optional[str],
        suspicious_link: Optional[str],
        classification: str
    ) -> Dict:
        """
        Auto-submit report when phishing is detected
        No button press required - happens automatically

        Returns report details
        """

        if classification != "phishing":
            return {"report_submitted": False, "reason": "message_is_legitimate"}

        # Generate unique report ID
        report_id = f"AG-{uuid.uuid4().hex[:8].upper()}"
        timestamp = datetime.utcnow()

        # Create report object
        report = {
            "report_id": report_id,
            "submitted_at": timestamp.isoformat(),
            "status": "submitted",
            "message_content": message_content[:500],  # Truncate if too long
            "sender_number": sender_number or "Unknown",
            "suspicious_link": suspicious_link or "No link detected",
            "authority": "997 Cybercrime Unit (Demo)",
            "submission_method": "automatic",
            "platform": "Absher Guard"
        }

        # Store report (in production, this would call external API)
        self.reports_submitted.append(report)

        return {
            "report_submitted": True,
            "report_id": report_id,
            "submitted_at": timestamp.isoformat(),
            "authority": "997 Cybercrime Unit (Demo)",
            "confirmation_message_ar": (
                f"✅ تم تقديم بلاغ تلقائي إلى الجهات المختصة\n"
                f"رقم البلاغ: {report_id}\n"
                f"الوقت: {timestamp.strftime('%Y-%m-%d %H:%M')}\n"
                f"الجهة: 997 - مكافحة الجرائم الإلكترونية (تجريبي)\n\n"
                f"ملاحظة: هذا نظام تجريبي للعرض"
            ),
            "confirmation_message_en": (
                f"✅ A report has been automatically submitted to relevant authorities\n"
                f"Report ID: {report_id}\n"
                f"Time: {timestamp.strftime('%Y-%m-%d %H:%M')}\n"
                f"Authority: 997 - Cybercrime Unit (Demo)\n\n"
                f"Note: This is a demo system for demonstration purposes"
            )
        }

    def get_report_statistics(self) -> Dict:
        """Get statistics about submitted reports"""
        total_reports = len(self.reports_submitted)

        if total_reports == 0:
            return {
                "total_reports": 0,
                "today_reports": 0,
                "this_week_reports": 0
            }

        # Calculate time-based stats
        now = datetime.utcnow()
        today_count = 0
        week_count = 0

        for report in self.reports_submitted:
            report_time = datetime.fromisoformat(report["submitted_at"])
            time_diff = (now - report_time).total_seconds()

            if time_diff < 86400:  # 24 hours
                today_count += 1
            if time_diff < 604800:  # 7 days
                week_count += 1

        return {
            "total_reports": total_reports,
            "today_reports": today_count,
            "this_week_reports": week_count
        }

    def get_recent_reports(self, limit: int = 10) -> list:
        """Get recent reports for dashboard"""
        return sorted(
            self.reports_submitted,
            key=lambda x: x["submitted_at"],
            reverse=True
        )[:limit]


# Initialize global report system
report_system = AutoReportSystem()
