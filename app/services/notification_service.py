from app.models import alerts_db, users_db
from datetime import datetime

class NotificationService:
    @staticmethod
    def send_notification(alert_id: int):
        alert = next((a for a in alerts_db if a.id == alert_id), None)
        if not alert:
            return "Alert not found"
        for user in users_db:
            if user.id in alert.user_ids:
                print(f"Sending notification to {user.email}: {alert.title} - {alert.message}")

    @staticmethod
    def send_reminders():
        now = datetime.now()
        for alert in alerts_db:
            if alert.status == "unread" and (now - alert.created_at).seconds > 7200:
                NotificationService.send_notification(alert.id)