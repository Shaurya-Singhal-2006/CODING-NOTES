from pymongo import MongoClient
from dotenv import load_dotenv
import os

load_dotenv()

uri = os.getenv("uri")
Client = MongoClient(uri)
db = Client["hackathon"]

users = db["users"]

moreInfo = db["moreInfo"]

email = db["email"]

students = db["students"]