from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

class AlertCreate(BaseModel):
    title: str
    message: str
    user_ids: List[int]

class AlertUpdate(BaseModel):
    title: Optional[str] = None
    message: Optional[str] = None
    status: Optional[str] = None

class UserCreate(BaseModel):
    name: str
    email: str
    team_id: Optional[int] = None

class AlertResponse(BaseModel):
    id: int
    title: str
    message: str
    created_at: datetime
    status: str
    user_ids: List[int]

class UserResponse(BaseModel):
    id: int
    name: str
    email: str
    team_id: Optional[int] = None
    subscribed_alerts: List[int]