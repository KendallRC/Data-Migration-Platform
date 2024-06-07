from pymongo import MongoClient

# Conectar a MongoDB
mongo_uri = "mongodb://mongodb:mongodb@localhost:31058/dev"
client = MongoClient(mongo_uri)


# Seleccionar la base de datos
db = client['dev']

# Seleccionar la colección
coleccion = db['prueba']

# Obtener todos los documentos de la colección
documentos = coleccion.find()

# Iterar sobre los documentos y mostrarlos
for documento in documentos:
    print(documento)
