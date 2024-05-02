from pymongo.mongo_client import MongoClient
from dotenv import load_dotenv
import os

load_dotenv()

def get_mongo_connector():
  
  MONGO_URL = os.getenv("MONGO_URL")

  try:
      cnx = MongoClient(MONGO_URL)
    
      cnx.admin.command('ping')
      
      print("You successfully connected to MongoDB!")
      
  except Exception as e:
      print(e)
      
      return None