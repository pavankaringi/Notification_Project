from fastapi import FastAPI, HTTPException
from app.schemas import AlertCreate, AlertUpdate, UserCreate
from app.services.alert_service import AlertService
from app.services.user_service import UserService
from app.services.notification_service import NotificationService
from app.utils.scheduler import start_scheduler

app = FastAPI(title="Alerting & Notification Platform")

# Start background scheduler
start_scheduler()

# User endpoints
@app.post("/users")
def create_user(user: UserCreate):
    return UserService.create_user(user.name, user.email, user.team_id)

@app.get("/users/{user_id}")
def get_user(user_id: int):
    user = UserService.get_user(user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

# Alert endpoints
@app.post("/alerts")
def create_alert(alert: AlertCreate):
    new_alert = AlertService.create_alert(alert.title, alert.message, alert.user_ids)
    NotificationService.send_notification(new_alert.id)
    return new_alert

@app.get("/alerts/{alert_id}")
def get_alert(alert_id: int):
    alert = AlertService.get_alert(alert_id)
    if not alert:
        raise HTTPException(status_code=404, detail="Alert not found")
    return alert

@app.put("/alerts/{alert_id}")
def update_alert(alert_id: int, alert_update: AlertUpdate):
    updated_alert = AlertService.update_alert(alert_id, alert_update.title, alert_update.message, alert_update.status)
    if not updated_alert:
        raise HTTPException(status_code=404, detail="Alert not found")
    return updated_alert

@app.delete("/alerts/{alert_id}")
def delete_alert(alert_id: int):
    if AlertService.archive_alert(alert_id):
        return {"detail": "Alert archived"}
    raise HTTPException(status_code=404, detail="Alert not found")