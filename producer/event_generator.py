from kafka import KafkaProducer
import json
import random
import time

producer = KafkaProducer(
    bootstrap_servers='kafka:29092',
    value_serializer=lambda v: json.dumps(v).encode('utf-8')
)

users=[101,102,103,104]
products=[1,2,3,4,5,6,7,8]
actions=["view","click","cart","purchase"]

while True:

    event={
        "user_id":random.choice(users),
        "product_id":random.choice(products),
        "action":random.choice(actions),
        "timestamp":time.time()
    }

    producer.send("ecommerce-events",event)
    producer.flush()

    print("Sent:",event)

    time.sleep(2)