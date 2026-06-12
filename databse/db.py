from pymongo import MongoClient
from dotenv import load_dotenv
import os

load_dotenv()

MONGODB_URI = os.getenv("MONGODB_URI", "mongodb://localhost:27017")
client = None
books_collection = None
members_collection = None

try:
    client = MongoClient(MONGODB_URI, serverSelectionTimeoutMS=5000)
    client.admin.command("ping")
    db = client["library_db"]
    books_collection = db["books"]
    members_collection = db["members"]
except Exception:
    books_collection = None
    members_collection = None