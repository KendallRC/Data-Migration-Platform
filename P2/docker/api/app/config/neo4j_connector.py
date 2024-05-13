import os

from dotenv import load_dotenv

from neo4j import GraphDatabase

load_dotenv()

def get_neo4j_connector(username, password,url):
  

  try:
      cnx = GraphDatabase.driver(url, auth=(username, password))
      
      print("You successfully connected to Neo4j!")
      
      return cnx

  except Exception as e:
      print(e)
      
      return None