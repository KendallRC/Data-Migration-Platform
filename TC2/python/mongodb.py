from pymongo import MongoClient

# Configuración de la conexión
mongo_uri = "mongodb://mongodb:mongodb@localhost:30435/dev"
client = MongoClient(mongo_uri)

# Selección de la base de datos
db = client['dev']

# Selección de la colección (creación si no existe)
coleccion = db['prueba2']

# Datos a insertar
datos = [
    {"nombre": "Dylan", "edad": 28, "ciudad": "Madrid"},
    {"nombre": "Carlos", "edad": 22, "ciudad": "Barcelona"},
    {"nombre": "Kendall", "edad": 35, "ciudad": "Valencia"}
]

# Insertar datos
resultado = coleccion.insert_many(datos)

# Verificar inserción
print(f'Documentos insertados con los IDs: {resultado.inserted_ids}')
