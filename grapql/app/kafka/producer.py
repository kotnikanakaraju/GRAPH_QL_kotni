from kafka import KafkaProducer 
import json 
import time
import random 
producer=KafkaProducer(
    bootstrap_servers="localhost:9092",
    value_serializer=lambda v:json.dumps(v).encode("utf-8") 
)

while True:
    event={
        "user_id": random.randint(1,5),
        "active_minutes": random.randint(1,5)
    }

    producer.send("user_activity",value=event)
    print("produced:",event)
    time.sleep(5) 

