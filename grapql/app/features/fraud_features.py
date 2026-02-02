from sqlalchemy import func
from app.db.database import SessionLocal
from app.db.models import Transaction
from app.cache.redis_client import redis_client

def avg_transaction_amount(user_id: int) -> float:
    db = SessionLocal()
    avg = db.query(
        func.avg(Transaction.amount)
    ).filter(
        Transaction.user_id == user_id
    ).scalar()
    db.close()
    return round(avg or 0, 2)

def transaction_velocity(user_id: int) -> int:
    value = redis_client.get(f"user:{user_id}:txn_count_10min")
    return int(value) if value else 0
