from pymongo import MongoClient 
 
# run " mongosh " to check if the server is running  
 
from dotenv import load_dotenv
import os
load_dotenv()
uri = os.getenv("uri")

# connecting the backend 
Client = MongoClient(uri) 
 
# created a database  
db = Client["hackathon"] 
 
# Atlas Cluster 
#      ↓ 
#   hackathon       ← database 
 
 
# selecting a collection in the data base 
users = db["users"] 
 
# Atlas Cluster 
#      ↓ 
#   hackathon 
#      ↓ 
#     users