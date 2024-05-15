from flask import Flask, request, abort, jsonify

#from config.neo4j_connector import get_neo4j_connector

from config.mongo_connector import get_mongo_connector

from repository.mongoDBRepository import MongoDBRepository

#from repository.neo4jRepository import Neo4jRepository

from flask_cors import CORS
import os

#mongoDBRepository = MongoDBRepository(get_mongo_connector())
import firebase_admin
from firebase_admin import credentials
from firebase_admin import firestore

"""
# Descarga el archivo JSON de configuración desde Firebase y guárdalo en tu proyecto
cred = credentials.Certificate("https://console.firebase.google.com/project/app-mobile-6a371/database/app-mobile-6a371-default-rtdb/data/~2F?hl=es-419.json")
firebase_admin.initialize_app(cred)
"""
cnx = get_mongo_connector()

"""
NEO4J_USERNAME = os.getenv("NEO4J_USERNAME")
NEO4J_PASSWORD = os.getenv("NEO4J_PASSWORD")
NEO4J_URL = os.getenv("NEO4J_URL")
neo4jRepository = Neo4jRepository(get_neo4j_connector(NEO4J_USERNAME,NEO4J_PASSWORD,NEO4J_URL))
"""
app = Flask(__name__)

CORS(app)
# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
# MONGO PART #1
# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
@app.route('/filter_by_title_mongo/<title>/<plot>/<cast>/<directors>/<userId>', methods=['GET'])
def filter_by_title_mongo(title, plot, cast, directors, userId):
  prueba = MongoDBRepository(cnx)


"""
@app.route('/filter_by_cast_mongo<cast>', methods=['GET'])
def filter_by_cast_mongo(cast):
  pass

@app.route('/filter_by_plot_mongo<plot>', methods=['GET'])
def filter_by_plot_mongo(plot):
  pass

@app.route('/filter_by_director_mongo<director>', methods=['GET'])
def filter_by_director_mongo(director):
  pass
# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
# MONGO PART #2
# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
@app.route('/get_movies_by_actor_director_mongo<actor>', methods=['GET'])
def get_movies_by_actor_director_mongo(actor):
    pass

@app.route('/get_movies_by_director_mongo<director>', methods=['GET'])
def get_movies_by_director_mongo(director):
    pass

@app.route('/get_movies_by_director_actor_mongo<director>', methods=['GET'])
def get_movies_by_director_actor_mongo(director):
    pass
# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
# NEO4J PART #1
# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -

@app.route('/filter_by_title_neo4j<title>', methods=['GET'])
def filter_by_title_neo4j(title):
  pass

@app.route('/filter_by_cast_neo4j<cast>', methods=['GET'])
def filter_by_cast_neo4j(cast):
  pass

@app.route('/filter_by_plot_neo4j<plot>', methods=['GET'])
def filter_by_plot_neo4j(plot):
  pass

@app.route('/filter_by_director_neo4j<director>', methods=['GET'])
def filter_by_director_neo4j(director):
  pass
# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
# NEO4J PART #2
# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
@app.route('/get_movies_by_actor_director_ne4j<actor>', methods=['GET'])
def get_movies_by_actor_director_ne4j(actor):
    pass

@app.route('/get_movies_by_director_ne4j<director>', methods=['GET'])
def get_movies_by_director_ne4j(director):
    pass

@app.route('/get_movies_by_director_actor_ne4j<director>', methods=['GET'])
def get_movies_by_director_actor_ne4j(director):
    pass
# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
# PROMETHEUS METRICS
# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
"""

@app.route('/', methods=['GET'])
def test():
  return "test"
if __name__ == '__main__':
    app.run(debug=True)
