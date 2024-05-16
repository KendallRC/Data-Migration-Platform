from flask import Flask, request, abort, jsonify
#from config.neo4j_connector import get_neo4j_connector
from config.mongo_connector import get_mongo_connector
from repository.mongoDBRepository import MongoDBRepository
from config.neo4j_connector import get_neo4j_connector
from repository.neo4jRepository import Neo4jRepository
#from repository.neo4jRepository import Neo4jRepository
from flask_cors import CORS
import os
import firebase_admin
from firebase_admin import firestore
from firebase_admin import credentials, db, initialize_app

# Descarga el archivo JSON de configuración desde Firebase y guárdalo en tu proyecto
#cred = credentials.Certificate('app-mobile-6a371-firebase-adminsdk-tval3-30082b4646.json')
#firebase_admin.initialize_app(cred)

cnx = get_mongo_connector()
NEO4J_PASSWORD = "movies"
NEO4J_USERNAME = "movies"
NEO4J_URL = "neo4j+s://demo.neo4jlabs.com:7687"
neo4jRepository = Neo4jRepository(get_neo4j_connector(NEO4J_USERNAME,NEO4J_PASSWORD,NEO4J_URL),MongoDBRepository(cnx))

"""
NEO4J_USERNAME = os.getenv("NEO4J_USERNAME")
NEO4J_PASSWORD = os.getenv("NEO4J_PASSWORD")
NEO4J_URL = os.getenv("NEO4J_URL")
neo4jRepository = Neo4jRepository(get_neo4j_connector(NEO4J_USERNAME,NEO4J_PASSWORD,NEO4J_URL))
"""
app = Flask(__name__)

CORS(app)


#########################################################################################################################################
########################################################### GET USERNAME FIREBASE #######################################################
#########################################################################################################################################


def get_username(userID):
  try:
    cred = credentials.Certificate("./app-mobile-6a371-firebase-adminsdk-tval3-30082b4646.json")

    initialize_app(cred, {
      'databaseURL': 'https://app-mobile-6a371-default-rtdb.firebaseio.com/'
      }
    )

    datos = db.reference("/").get()

    name = datos[userID]['nombre']
    
    return name
    
  except Exception as e:
    return None


#########################################################################################################################################
############################################################### MONGO QUERYS ############################################################
#########################################################################################################################################


#########################################################################################################################################
###################################################### FILTER BY TITLE, PLOT, CAST, DIRECTORS ###########################################
#########################################################################################################################################

@app.route('/filter_by_title_mongo/<title>/<plot>/<cast>/<directors>/<userId>', methods=['GET'])
def filter_by_title_mongo(title, plot, cast, directors, userId):
 
  user = get_username(userId)
  
  prueba = MongoDBRepository(cnx)

  return jsonify(prueba.getMovies(title, plot, cast, directors, userId))
  
  
#########################################################################################################################################
############################################################## FILTER BY ACTOR ##########################################################
#########################################################################################################################################

@app.route('/get_movies_by_actor_mongo/<actor>/<userId>', methods=['GET'])
def get_movies_by_actor_director_mongo(actor, userId):
    prueba = MongoDBRepository(cnx)
    return jsonify(prueba.getMoviesCast(actor, userId))


#########################################################################################################################################
############################################################## FILTER BY DIRECTORS ######################################################
#########################################################################################################################################

@app.route('/get_movies_by_director_mongo/<director>/<userId>', methods=['GET'])
def get_movies_by_director_mongo(director, userId):
    prueba = MongoDBRepository(cnx)
    return jsonify(prueba.getMoviesDirector(director, userId))

# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
# NEO4J 
# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
#########################################################################################################################################
###################################################### FILTER BY TITLE, PLOT, CAST, DIRECTORS ###########################################
#########################################################################################################################################

@app.route('/filter_by_neo4j/<title>/<plot>/<cast>/<directors>/<user>', methods=['GET'])
def filter_by_neo4j(title, plot, cast, directors,user):
  return jsonify(neo4jRepository.buscarPeliculasTodosLosFiltros(title,plot,cast,directors,user))
  pass

#########################################################################################################################################
############################################################## FILTER BY ACTOR ##########################################################
#########################################################################################################################################

@app.route('/search_acted_movies_neo4j/<actor>/<user>', methods=['GET'])
def search_acted_movies_neo4j(actor,user):
  return jsonify(neo4jRepository.getPeliculasActuadas(actor,user))
  pass


#########################################################################################################################################
############################################################## FILTER BY DIRECTORS ######################################################
#########################################################################################################################################

@app.route('/search_directed_movies_neo4j/<director>/<user>', methods=['GET'])
def search_directed_movies_neo4j(director,user):
  return jsonify(neo4jRepository.getPeliculasDirigidas(director,user))
  pass


"""
# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
# PROMETHEUS METRICS
# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
"""

if __name__ == '__main__':
    app.run(debug=True)
