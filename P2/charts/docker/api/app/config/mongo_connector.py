import os

from dotenv import load_dotenv

import pymongo

load_dotenv()

def get_mongo_connector():
  MONGO_URL = os.getenv("MONGO_URL")

  cnx = pymongo.MongoClient(MONGO_URL)

  return cnx