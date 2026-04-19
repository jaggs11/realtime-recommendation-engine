from kafka import KafkaConsumer
from pymongo import MongoClient
import json

print("Recommendation Engine Started")

# connect to Kafka
consumer = KafkaConsumer(
    'ecommerce-events',
    bootstrap_servers='kafka:29092',
    value_deserializer=lambda m: json.loads(m.decode('utf-8'))
)

# connect to MongoDB
client = MongoClient("mongodb://mongodb:27017/")
db = client.recommender
collection = db.recommendations

# scoring weights
weights = {
    "view":1,
    "click":2,
    "cart":3,
    "purchase":5
}

for message in consumer:

    event = message.value

    user_id = event["user_id"]
    product_id = event["product_id"]
    action = event["action"]

    score = weights.get(action,0)

    print("Processing:",event)

    collection.update_one(
        {"user_id":user_id,"product_id":product_id},
        {"$inc":{"score":score}},
        upsert=True
    )