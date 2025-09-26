from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

# In-memory DB
users_db = []
alerts_db = []

class User(BaseModel):
    id: int
    name: str
    email: str
    team_id: Optional[int] = None
    subscribed_alerts: List[int] = []

class Alert(BaseModel):
    id: int
    title: str
    message: str
    created_at: datetime
    status: str = "unread"
    user_ids: List[int] = []