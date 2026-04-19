from flask import Flask,jsonify
from pymongo import MongoClient

app=Flask(__name__)

client=MongoClient("mongodb://mongodb:27017/")
db=client.recommender

@app.route("/")
def home():
    return jsonify({"status":"API running"})

app.run(host="0.0.0.0",port=5000)