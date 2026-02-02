from sqlalchemy import Column, Integer, Float, Date
from .database import Base

class UserActivity(Base):
    __tablename__ = "user_activity"

    user_id = Column(Integer, primary_key=True)
    session_duration = Column(Integer)
    event_date = Column(Date)


class Transaction(Base):
    __tablename__ = "transactions"

    user_id = Column(Integer, primary_key=True)
    amount = Column(Float)
    txn_date = Column(Date)
