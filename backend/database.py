from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017")

db = client["visual_ai_agent"]

activities = db["activities"]