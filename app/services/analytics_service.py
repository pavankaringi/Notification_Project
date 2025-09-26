from app.models import alerts_db

class AnalyticsService:
    @staticmethod
    def get_alert_count_by_status(status: str):
        return len([a for a in alerts_db if a.status == status])

    @staticmethod
    def get_total_alerts():
        return len(alerts_db)