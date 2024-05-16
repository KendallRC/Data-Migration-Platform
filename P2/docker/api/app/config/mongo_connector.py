from pymongo.mongo_client import MongoClient
from pymongo.mongo_client import MongoClient
from pymongo.server_api import ServerApi
#from dotenv import load_dotenv
import os

#load_dotenv()

def get_mongo_connector():
  
    #MONGO_URL = os.getenv("MONGO_URL")

    uri = "mongodb+srv://favargasc:6A90nYHfqrN5fez5@p2.ztzr4gb.mongodb.net/?retryWrites=true&w=majority&appName=P2"

    # Create a new client and connect to the server
    client = MongoClient(uri, server_api=ServerApi('1'))

    # Send a ping to confirm a successful connection
    try:
        client.admin.command('ping')
        print("Pinged your deployment. You successfully connected to MongoDB!")
    except Exception as e:
        print(e)
    
    return client

    """
    try:
        cnx = MongoClient(MONGO_URL)
        
        cnx.admin.command('ping')
        
        print("You successfully connected to MongoDB!")
        
    except Exception as e:
        print(e)
        
        return None
    """