from app.models import alerts_db, Alert
from datetime import datetime
from typing import List, Optional

class AlertService:
    @staticmethod
    def create_alert(title: str, message: str, user_ids: List[int]) -> Alert:
        alert_id = len(alerts_db) + 1
        alert = Alert(id=alert_id, title=title, message=message, created_at=datetime.now(), user_ids=user_ids)
        alerts_db.append(alert)
        return alert

    @staticmethod
    def get_alert(alert_id: int) -> Optional[Alert]:
        for alert in alerts_db:
            if alert.id == alert_id:
                return alert
        return None

    @staticmethod
    def update_alert(alert_id: int, title: str = None, message: str = None, status: str = None) -> Optional[Alert]:
        alert = AlertService.get_alert(alert_id)
        if alert:
            if title: alert.title = title
            if message: alert.message = message
            if status: alert.status = status
        return alert

    @staticmethod
    def archive_alert(alert_id: int) -> bool:
        alert = AlertService.get_alert(alert_id)
        if alert:
            alerts_db.remove(alert)
            return True
        return False