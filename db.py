from pymongo import MongoClient
import certifi
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

MONGO_URI = os.getenv("MONGO_URI")
DB_NAME = os.getenv("DB_NAME", "postcrossing")

try:
    client = MongoClient(MONGO_URI, tls=True, tlsCAFile=certifi.where())
    db = client[DB_NAME]
    db.command("ping")
    print(" Connected to MongoDB Atlas successfully!")
except Exception as e:
    print(" MongoDB connection failed:", e)
