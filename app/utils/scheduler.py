from apscheduler.schedulers.background import BackgroundScheduler
from app.services.notification_service import NotificationService

scheduler = BackgroundScheduler()

def start_scheduler():
    scheduler.add_job(NotificationService.send_reminders, 'interval', hours=2)
    scheduler.start()