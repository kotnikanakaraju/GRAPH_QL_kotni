from sqlalchemy import func 

from app.db.database import SessionLocal
from app.db.models import UserActivity 
from app.cache.redis_client import redis_client 

def avg_session_duration(user_id:int)->float:
    db=SessionLocal() 
    avg=db.query(func.avg(UserActivity.session_duration)).filter(UserActivity.user_id==user_id).scalar()
    db.close()
    return round(avg or 0,2)

def active_minutes_today(user_id:int)->int:
    value=redis_client.get(f"active_minutes:{user_id}")