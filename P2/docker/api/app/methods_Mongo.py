
from flask import jsonify
from pymongo.mongo_client import MongoClient
from pymongo.server_api import ServerApi
from bson.json_util import dumps
from datetime import datetime
import json

# ---------------------------------------------------------- CONEXIÓN A MONGO ATLAS -------------------------------------------------------------

uri = "mongodb+srv://kendallRC:Karc2809..@p2.bpprjuw.mongodb.net/?retryWrites=true&w=majority&appName=P2"
# Create a new client and connect to the server
client = MongoClient(uri, server_api=ServerApi('1'))
# Send a ping to confirm a successful connection
try:
    client.admin.command('ping')
    print("Pinged your deployment. You successfully connected to MongoDB!")
except Exception as e:
    print(e)

# Select the database and collection
db = client["sample_mflix"]
collection = db["movies"]


# -------------------------------------------------- OBTENER LAS PELICULAS POR CAST ---------------------------------------------------------

def getMoviesCast(cast, user):

    query = {
        "$search": {
            "index": "Movies",
            "text": { "query": cast, "path": "cast" } 
          
        }
    }
        # Ejecutar la consulta en Atlas Search
    results = collection.aggregate([query])

    #documentos_json = [doc for doc in results]

    # Mostrar los resultados
    for result in results:
        result['timestamp'] = datetime.now()
        del result["_id"]
        result["user"] = user
        insertDataLogs(result)
        print("\n",result)

# ---------------------------------------------- OBTENER LAS PELICULAS POR DIRECTOR -------------------------------------------------

def getMoviesDirector(director, user):

    query = {
        "$search": {
            "index": "Movies",
            "text": { "query": director, "path": "directors" } 
        }
    }

    
        # Ejecutar la consulta en Atlas Search
    results = collection.aggregate([query])

    #documentos_json = [doc for doc in results]

    # Mostrar los resultados
    for result in results:
        result['timestamp'] = datetime.now()
        del result["_id"]
        result["user"] = user
        insertDataLogs(result)
        print("\n",result)



# ------------------------------------- OBTENER LAS PELICULAS POR PLOD | TITLE | CAST | DIRECTOR ----------------------------------------------


def getMovies(title, plot, cast, director, user):

    query = {
        "$search": {
            "index": "Movies",
            "compound": {
                "must": [                  
                ]
            }
        },
        
    }

    # Verificar si titulo está vacío, y si no realizo la busqueda por titulo

    if title:
        query["$search"]["compound"]["must"].append({ "text": { "query": title, "path": "title" } })

    # Verificar si plot está vacío, y si no realizo la busqueda por plot

    if plot:    
        query["$search"]["compound"]["must"].append({ "text": { "query": plot, "path": "plot" } })
    
    # Verificar si cast está vacío, y si no realizo la busqueda por cast

    if cast:
        query["$search"]["compound"]["must"].append({ "text": { "query": cast, "path": "cast" } })

    # Verificar si director está vacío, y si no realizo la busqueda por director

    if director:
        query["$search"]["compound"]["must"].append({ "text": { "query": director, "path": "director" } })

    
    results = collection.aggregate([query])

    results = [json.loads(json.dumps(doc, default=str)) for doc in results]

    list = []

    # Mostrar los resultados
    for result in results:
        del result["_id"]
        result['timestamp'] = str(datetime.now())
        result["user"] = user
        result["_id"] = "test"
        print("\n\n",result['timestamp'])
        #insertDataLogs(result)
        print("\n",result)
        list.append()

    
    
   #list = jsonify(list)
    #print(list)




# ---------------------------------------------- INSERTAR DATOS EN COLECCTION LOGS -------------------------------------------------

def insertDataLogs(json):

    db = client["Logs"]
    collection = db["Logs"]  # Nombre de la colección

    # Insertar un solo documento
    collection.insert_one(json)



#getMoviesCast("Keanu Reeves", "Kendall Rodríguez")
#getMovies("matrix", "estimate", "", "", "Kendall Rodriguez")
getMoviesDirector("Stephen Herek", "kendall")

#getMoviesTitle("Matrix")
# Execute the Atlas Search query

"""
db = client["Logs"]
collection = db["Logs"]  # Nombre de la colección
collection.delete_many({})
"""