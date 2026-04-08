from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client["local_ai_assistant"]

print("Connected to MongoDB!")