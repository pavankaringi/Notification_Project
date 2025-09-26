from app.models import users_db, User
from typing import Optional

class UserService:
    @staticmethod
    def create_user(name: str, email: str, team_id: int = None) -> User:
        user_id = len(users_db) + 1
        user = User(id=user_id, name=name, email=email, team_id=team_id)
        users_db.append(user)
        return user

    @staticmethod
    def get_user(user_id: int) -> Optional[User]:
        for user in users_db:
            if user.id == user_id:
                return user
        return None

    @staticmethod
    def subscribe_user_to_alert(user_id: int, alert_id: int):
        user = UserService.get_user(user_id)
        if user and alert_id not in user.subscribed_alerts:
            user.subscribed_alerts.append(alert_id)