from flask import Flask, request, abort, jsonify
#from config.neo4j_connector import get_neo4j_connector
from config.mongo_connector import get_mongo_connector
from repository.mongoDBRepository import MongoDBRepository
#from repository.neo4jRepository import Neo4jRepository
from flask_cors import CORS
import os
import firebase_admin
from firebase_admin import credentials
from firebase_admin import firestore


# Descarga el archivo JSON de configuración desde Firebase y guárdalo en tu proyecto
cred = credentials.Certificate('app-mobile-6a371-firebase-adminsdk-tval3-30082b4646.json')
firebase_admin.initialize_app(cred)

cnx = get_mongo_connector()

"""
NEO4J_USERNAME = os.getenv("NEO4J_USERNAME")
NEO4J_PASSWORD = os.getenv("NEO4J_PASSWORD")
NEO4J_URL = os.getenv("NEO4J_URL")
neo4jRepository = Neo4jRepository(get_neo4j_connector(NEO4J_USERNAME,NEO4J_PASSWORD,NEO4J_URL))
"""
app = Flask(__name__)

CORS(app)



#########################################################################################################################################
############################################################### MONGO QUERYS ############################################################
#########################################################################################################################################


#########################################################################################################################################
###################################################### FILTER BY TITLE, PLOT, CAST, DIRECTORS ###########################################
#########################################################################################################################################

@app.route('/filter_by_title_mongo/<title>/<plot>/<cast>/<directors>/<userId>', methods=['GET'])
def filter_by_title_mongo(title, plot, cast, directors, userId):
  # Definir el ID del usuario que deseas consultar

  # Obtener la referencia al documento del usuario en Firestore
  user_ref = db.collection('users').document(userId)

  # Obtener el documento del usuario
  user_doc = user_ref.get()

  # Verificar si el documento existe
  if user_doc.exists:
      # Obtener los datos del documento como un diccionario
      user_data = user_doc.to_dict()

      # Acceder al nombre del usuario
      user_name = user_data.get('name')

      if user_name:
          print(f'El nombre del usuario con ID {userId} es: {user_name}')
      else:
          print(f'El usuario con ID {userId} no tiene un nombre asociado.')
  else:
      print(f'No se encontró ningún usuario con el ID {userId}.')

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

"""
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
