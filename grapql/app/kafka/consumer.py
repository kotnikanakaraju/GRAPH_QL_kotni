from kafka import kafkaConsumer 
import json 
from app.cache.redis_client import redis_client 

consumer=kafkaConsumer(
    "user_activity",
    "transactions",
    bootstrap_servers="localhost:9092",
    value_deserializer=lambda v:json.loads(v.decode("utd-8")) 

)

for message in consumer:
    data=message.vale 

    if message.topic=="user_activity":
        user_id=data["user_id"]
        minutes=data["active_minutes"]
        key=f"active-minutes:{user_id}:active_minutes"
        redis_client.incrby(key,minutes)
        redis_client.expire(key,86400)
        print("updated active minutes:",user_id)

    if message.topic=="transactions:"
        user_id=data["user_id"]
        key=f"user:{user_id}:txn_count_10min"
        redis_client.incr(key)
        redis_client.expire(key,600)
        print("updated txn count:",user_id)
