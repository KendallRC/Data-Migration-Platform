import os
import json
import pymysql
import os
import pika
from elasticsearch import Elasticsearch
import os
import json
import time
import pymysql
import os
import pika
from elasticsearch import Elasticsearch

#  -------------------------------------------------- CAMBIO PUERTOS ------------------------------------------------------------

# Configuración de rabbit

portRabbit = 5672
RABBIT_MQ_PASSWORD=os.getenv('RABBITMQ_DEFAULT_PASS')
RABBIT_MQ_USER = os.getenv('RABBITMQ_DEFAULT_USER')
RABBIT_HOST = os.getenv('RABBIT_MQ')

credentials = pika.PlainCredentials(RABBIT_MQ_USER, RABBIT_MQ_PASSWORD)

"""
credentials = pika.PlainCredentials("IC4302", "dev")
portRabbit = 31308
RABBIT_HOST = "localhost"
RABBIT_MQ_USER = "IC4302"
RABBIT_MQ_PASSWORD = "dev"

"""


params = pika.ConnectionParameters(host=RABBIT_HOST, port=portRabbit,credentials=credentials)

# Configuración de Elastic 

ELASTIC_USER = os.getenv('ELASTICSEARCH_USERNAME')
ELASTIC_PASSWORD = os.getenv('ELASTICSEARCH_PASSWORD')
ELASTIC_HOST = os.getenv('ELASTIC-SV')

direccion_cluster = 'http://' + ELASTIC_HOST + ':9200'
"""
direccion_cluster = 'http://' + "localhost" + ':30760'



ELASTIC_USER = "IC4302"
ELASTIC_PASSWORD = "dev"
"""

mysql_database = "dev"

credenciales = {'basic_auth': (ELASTIC_USER, ELASTIC_PASSWORD)}
es = Elasticsearch([direccion_cluster], **credenciales)

topic = None


job_id_actual = ""

old_topic = ""

# ---------------------------------------------- Funciones de elastic ----------------------------------------------------------

def obtenerSourceQueue(job_id):

    # Consulta de búsqueda para cualquier documento sin filtro por job_id
    query = {
        "query": {
            "match_all": {}  # Obtener todos los documentos
        },
          
    }


    # Realizar la consulta de búsqueda al índice "jobs"
    try:
        search_results = es.search(index='jobs', body=query)

        hits = search_results['hits']['hits']        

        # Recorrer los resultados e imprimir el valor específico de "source_queue" dentro de "stages"
        for hit in hits:
            if(job_id == "" or hit['_source']['job_id'] == job_id):
                stages = hit['_source']['stages']
                for stage in stages:
                    if stage.get('name') == 'extract':  # Verificar si el nombre de la etapa es "extract"
                        source_queue_value = stage.get('source_queue')

                        return source_queue_value

    except Exception as e:
        print("Error al realizar la búsqueda en Elasticsearch:", e)





def obtenerCNXDataSource(job_id):
    # Definir la consulta de búsqueda
    query = {
        "query": {
            "match_all": {}  # Obtener todos los documentos
        },
          
    }

    # Realizar la consulta de búsqueda al índice "jobs"
    try:
        search_results = es.search(index='jobs', body=query)
        hits = search_results['hits']['hits']

        # Recorrer los resultados e imprimir el valor de "source/data_source" y buscar el URL correspondiente
        for hit in hits:
            if(job_id == "" or hit['_source']['job_id'] == job_id):
                source_data_source = hit['_source']['source']['data_source']
                data_sources = hit['_source']['data_sources']

                for source in data_sources:
                    
                    
                    if source['name'] == source_data_source:
                        mysql_host = source['url']
                        mysql_port = int(source['port'])
                        mysql_user = source['usuario']
                        mysql_password = source['password']
                    
                        return [mysql_host, mysql_port, mysql_user, mysql_password]
    except Exception as e:
        print("Error al realizar la búsqueda en Elasticsearch:", e)


def obtenerQueryGroupSource(job_id):
    # Definir la consulta de búsqueda para obtener source/expression y grp_size
    query = {
        "query": {
            "match_all": {}  # Obtener todos los documentos
        },
          
    }


    try:
        # Realizar la consulta de búsqueda al índice "jobs"
        search_results = es.search(index='jobs', body=query)
        hits = search_results['hits']['hits']

        # Inicializar variables para almacenar los valores
        source_expression = None
        grp_size = None

        # Recorrer los resultados e imprimir los valores de "source/expression" y "grp_size"
        for hit in hits:
            if(job_id == "" or hit['_source']['job_id'] == job_id):
                source_expression = hit['_source']['source']['expression']
                grp_size = hit['_source']['source']['grp_size']     
              
                return source_expression, grp_size
    except Exception as e:
        print("Error al realizar la búsqueda en Elasticsearch:", e)


def actualizar_docs(job_id, group_id, datos):

    
    # Configura la conexión a Elasticsearch
   
    hits = []

    while hits == []:

       
        # Realiza una búsqueda para obtener el ID del documento basado en job_id y group_id
        query = {
            "query": {
                "bool": {
                    "must": [
                        {"match": {"job_id": job_id}},
                        {"match": {"group_id": group_id}}
                    ]
                }
            }
        }


        search_results = es.search(index="groups", body=query)
        hits = search_results['hits']['hits']


    # Verifica si se encontró un documento que coincida con los criterios de búsqueda
    if hits:
        # Busca el documento que tenga exactamente el job_id y group_id buscados
        for hit in hits:
            if hit['_source']['job_id'] == job_id and hit['_source']['group_id'] == group_id:
                
                doc_id = hit['_id']
                break
        else:
            return "No se encontró ningún documento con el job_id y group_id especificados."

        # Actualiza el documento en Elasticsearch para agregar el campo 'docs'
        actualizacion = {
            "doc": {
                "docs": datos
            }
        }

        
        # Ejecuta la actualización del documento
        response = es.update(index="groups", id=doc_id, body=actualizacion)

        # Retorna la respuesta de Elasticsearch
        return response
    else:
        return "No se encontró ningún documento que coincida con los criterios de búsqueda."



def obtenerDestinationQueue(job_id):

    query = {
            "query": {
                "match_all": {}
            }
        }

    # Ejecutar la consulta en Elasticsearch
    search_results = es.search(index="jobs", body=query)
    hits = search_results['hits']['hits']

    # Verificar si se encontraron documentos
    
    for hit_1 in  hits:
            
        if(job_id == "" or hit_1['_source']['job_id'] == job_id):
            # Obtener el valor de "stages/destination_queue" del primer documento
            destination_queue_value = hits[0]['_source']['stages'][0]['destination_queue']
        
            # Dividir la cadena original en función del símbolo ">"
            partes = destination_queue_value.split("->")

            # Guardar las partes separadas en variables diferentes
            parte1 = partes[0].strip("%{")  # Eliminar los caracteres "%{" al principio
            nombreTransformacion = parte1.split("->")[0]  # Extraer solo el nombre "transform"
            transformacion = partes[1].strip()
            nombreDestino = partes[2].strip("}%")  # Eliminar el caracter "}" y "%"

            acceso = "stages." + parte1
        
            query = {
            "query": {
                "match_all": {}
            }
            }

            search_results = es.search(index="jobs", body=query)
            hits = search_results['hits']['hits']

            # Recorrer los resultados e imprimir el valor específico de "source_queue" dentro de "stages"
            for hit in hits:
                if(job_id == "" or hit['_source']['job_id'] == job_id):
                    stages = hit['_source']['stages']
                    for stage in stages:
                        if stage.get('name') == nombreTransformacion:  # Verificar si el nombre de la etapa es "extract"
                            transformation = stage.get('transformation')
                            for transform in transformation:
                                if transform.get('name') == nombreDestino: 
                                    destination_queue = transform.get("source_queue")
                                   
                                    return destination_queue
                  
    else:
        print("No se encontraron documentos que coincidan con la consulta.")

    
# --------------------------------------------- Funciones de MariaDB --------------------------------------------------------

def execute_query(query, offset, limit):

    query = f"{query} LIMIT {offset}, {limit}"

  

    # Configurar la conexión a la base de datos MariaDB
    try:
        connection = pymysql.connect(
            host=mysql_host,
            user=mysql_user,
            password=mysql_password,
            database=mysql_database,
            port=mysql_port,
            cursorclass=pymysql.cursors.DictCursor  # Esto para obtener los resultados como diccionarios
        )

        with connection.cursor() as cursor:
            # Ejecutar el query
            cursor.execute(query)

            # Obtener los resultados de la consulta
            resultados = cursor.fetchall()

            # Cerrar la conexión
            connection.close()

            # Retornar los resultados
            return resultados
    except Exception as e:
        print("Error al ejecutar la consulta en MariaDB:", e)
        return None


# ----------------------------------------------------- RABBIT ---------------------------------------------------------------


def sendMessageRabbit(topic, jobId, groupId, channel, cnx):

    try:

        # Declara la cola a la que enviarás los mensajes
        channel.queue_declare(queue=topic)

        # Define el mensaje en formato JSON
        mensaje_json = json.dumps({"job_id": jobId, "group_id": groupId})

        # Publica el mensaje en la cola
        #channel.basic_publish(exchange='', routing_key=topic, body=mensaje_json)
        channel.basic_publish(exchange='', routing_key=topic, body=mensaje_json)
        print("Mensaje JSON enviado a la cola.")

  
    except Exception as e:
        print("Connection could not be established: ", e)



# ------------------------------------------------------- MAIN ------------------------------------------------------------------



def callback(ch, method, properties, body):

    global topic


    print("recibe un mensaje")
    mensaje_json = json.loads(body)

    print(mensaje_json)
    
    # Acceder al valor "100" en "job-606-100"
    offset = mensaje_json["group_id"].split("-")[1]

    job_id = mensaje_json["job_id"]
    group_id = mensaje_json["group_id"]
    
    global job_id_actual


    global mysql_host
    global mysql_port
    global mysql_user
    global mysql_password

   
    mysql_host, mysql_port, mysql_user, mysql_password = obtenerCNXDataSource(job_id)

    """
    mysql_host = "localhost"
    mysql_port = 30001
    mysql_user = "IC4302"
    mysql_password = "dev"

    """

    query, grp_size = obtenerQueryGroupSource(job_id)

    destination_queue = obtenerDestinationQueue(job_id)

    global old_topic 

    if(job_id != job_id_actual and job_id_actual != ""):

        sendMessageRabbit(old_topic, job_id, group_id, canal, cnx)

        old_topic = destination_queue

        job_id_actual = job_id

        cnx.close()

        main(True)


    # Imprimir el valor obtenido
    job_id_actual = job_id

    results = execute_query(query, offset, grp_size)

    actualizar_docs(job_id, group_id, results)

    
    old_topic = destination_queue
    sendMessageRabbit(destination_queue, job_id, group_id, canal, cnx)
   



def main(nuevoJob):

    global topic
   
    global job_id_actual

    while(topic == None or nuevoJob):
        
        topic = obtenerSourceQueue(job_id_actual)
     
        if(topic != None):
            break

    global canal 
    global cnx

    try:
        cnx = pika.BlockingConnection(params)
        print("Connection established successfully.")

        channel = cnx.channel()

        canal = channel

        channel.queue_declare(queue=topic)

        channel.basic_consume(
            queue=topic, on_message_callback=callback, auto_ack=True)

        print(' [*] Esperando mensajes. Presiona CTRL+C para salir.')

        channel.start_consuming()
        cnx.close()    
    except Exception as e:
        print("Connection could not be established: ", e)



main(False)
#  -------------------------------------------------- CAMBIO PUERTOS ------------------------------------------------------------

portRabbit = 5672
hostRabbit = "rabbit-sv"

#portRabbit = 30957
#hostRabbit = "localhost"

mysql_database = "dev"
# Configuración de rabbit
credentials = pika.PlainCredentials('IC4302', "dev")

params = pika.ConnectionParameters(host=hostRabbit, port=portRabbit,credentials=credentials)

# Configuración de Elastic 
es = Elasticsearch(['http://elastic-sv:9200'])  # Reemplaza localhost con la dirección de tu clúster
#es = Elasticsearch(['http://localhost:31220'])  # Reemplaza localhost con la dirección de tu clúster


# ---------------------------------------------- Funciones de elastic ----------------------------------------------------------

def obtenerSourceQueue():

    # Definir la consulta de búsqueda
    query = {
        "query": {
            "match_all": {}  # "match_all" en minúsculas
        },
        "_source": ["stages"]
    }

    # Realizar la consulta de búsqueda al índice "jobs"
    try:
        search_results = es.search(index='jobs', body=query)
        hits = search_results['hits']['hits']

        # Recorrer los resultados e imprimir el valor específico de "source_queue" dentro de "stages"
        for hit in hits:
            stages = hit['_source']['stages']
            for stage in stages:
                if stage.get('name') == 'extract':  # Verificar si el nombre de la etapa es "extract"
                    source_queue_value = stage.get('source_queue')
                 
                    return source_queue_value

    except Exception as e:
        print("Error al realizar la búsqueda en Elasticsearch:", e)




def obtenerDestinationQueue(job_id):
    # Definir la consulta de búsqueda
    query = {
        "query": {
            "term": {"job_id": job_id}
        },
        "_source": ["stages"]
    }

    # Realizar la consulta de búsqueda al índice "jobs"
    try:
        search_results = es.search(index='jobs', body=query)
        hits = search_results['hits']['hits']

        # Recorrer los resultados e imprimir el valor específico de "source_queue" dentro de "stages"
        for hit in hits:
            stages = hit['_source']['stages']
            for stage in stages:
                if stage.get('name') == 'extract':  # Verificar si el nombre de la etapa es "extract"
                    destination_queue_value = stage.get('destination_queue')
                   
                    return destination_queue_value

    except Exception as e:
        print("Error al realizar la búsqueda en Elasticsearch:", e)



def obtenerCNXDataSource(job_id):
    # Definir la consulta de búsqueda
    query = {
        "query": {
            "term": {"job_id": job_id}
        },
        "_source": ["source.data_source", "data_sources"]
    }

    # Realizar la consulta de búsqueda al índice "jobs"
    try:
        search_results = es.search(index='jobs', body=query)
        hits = search_results['hits']['hits']

        # Recorrer los resultados e imprimir el valor de "source/data_source" y buscar el URL correspondiente
        for hit in hits:
            source_data_source = hit['_source']['source']['data_source']
            data_sources = hit['_source']['data_sources']

            for source in data_sources:
                
                
                if source['name'] == source_data_source:
                    mysql_host = source['url']
                    mysql_port = int(source['port'])
                    mysql_user = source['usuario']
                    mysql_password = source['password']
              
                    return [mysql_host, mysql_port, mysql_user, mysql_password]
    except Exception as e:
        print("Error al realizar la búsqueda en Elasticsearch:", e)


def obtenerQueryGroupSource(job_id):
    # Definir la consulta de búsqueda para obtener source/expression y grp_size
    query = {
        "query": {
            "term": {"job_id": job_id}
        },
        "_source": ["source.expression", "source.grp_size"]
    }

    try:
        # Realizar la consulta de búsqueda al índice "jobs"
        search_results = es.search(index='jobs', body=query)
        hits = search_results['hits']['hits']

        # Inicializar variables para almacenar los valores
        source_expression = None
        grp_size = None

        # Recorrer los resultados e imprimir los valores de "source/expression" y "grp_size"
        for hit in hits:
            source_expression = hit['_source']['source']['expression']
            grp_size = hit['_source']['source']['grp_size']
       
        
        return source_expression, grp_size
    except Exception as e:
        print("Error al realizar la búsqueda en Elasticsearch:", e)


def actualizar_docs(job_id, group_id, datos):

    
    # Configura la conexión a Elasticsearch
   
    hits = []

    while hits == []:

       
        # Realiza una búsqueda para obtener el ID del documento basado en job_id y group_id
        query = {
            "query": {
                "bool": {
                    "must": [
                        {"match": {"job_id": job_id}},
                        {"match": {"group_id": group_id}}
                    ]
                }
            }
        }


        search_results = es.search(index="groups", body=query)
        hits = search_results['hits']['hits']


    # Verifica si se encontró un documento que coincida con los criterios de búsqueda
    if hits:
        # Busca el documento que tenga exactamente el job_id y group_id buscados
        for hit in hits:
            if hit['_source']['job_id'] == job_id and hit['_source']['group_id'] == group_id:
                
                doc_id = hit['_id']
                break
        else:
            return "No se encontró ningún documento con el job_id y group_id especificados."

        # Actualiza el documento en Elasticsearch para agregar el campo 'docs'
        actualizacion = {
            "doc": {
                "docs": datos
            }
        }
        
        # Ejecuta la actualización del documento
        response = es.update(index="groups", id=doc_id, body=actualizacion)


        # Retorna la respuesta de Elasticsearch
        return response
    else:
        return "No se encontró ningún documento que coincida con los criterios de búsqueda."



def obtenerDestinationQueue(job_id):

    query = {
        "query": {
            "term": {"job_id": job_id}
        },
        "_source": ["stages.destination_queue"]
    }

    # Ejecutar la consulta en Elasticsearch
    search_results = es.search(index="jobs", body=query)
    hits = search_results['hits']['hits']

    # Verificar si se encontraron documentos
    
    if hits:
        # Obtener el valor de "stages/destination_queue" del primer documento
        destination_queue_value = hits[0]['_source']['stages'][0]['destination_queue']
     
        # Dividir la cadena original en función del símbolo ">"
        partes = destination_queue_value.split("->")

        # Guardar las partes separadas en variables diferentes
        parte1 = partes[0].strip("%{")  # Eliminar los caracteres "%{" al principio
        nombreTransformacion = parte1.split("->")[0]  # Extraer solo el nombre "transform"
        transformacion = partes[1].strip()
        nombreDestino = partes[2].strip("}%")  # Eliminar el caracter "}" y "%"

        acceso = "stages." + parte1
      
        query = {
        "query": {
            "match_all": {}
        },
        "_source": ["stages"]
        }

        search_results = es.search(index="jobs", body=query)
        hits = search_results['hits']['hits']

        # Recorrer los resultados e imprimir el valor específico de "source_queue" dentro de "stages"
        for hit in hits:
            stages = hit['_source']['stages']
            for stage in stages:
                if stage.get('name') == nombreTransformacion:  # Verificar si el nombre de la etapa es "extract"
                    transformation = stage.get('transformation')
                    for transform in transformation:
                        if transform.get('name') == nombreDestino: 
                            destination_queue = transform.get("source_queue")
                            return destination_queue
                  
    else:
        print("No se encontraron documentos que coincidan con la consulta.")

    
# --------------------------------------------- Funciones de MariaDB --------------------------------------------------------

def execute_query(query, offset, limit):

    query = f"{query} LIMIT {offset}, {limit}"

  

    # Configurar la conexión a la base de datos MariaDB
    try:
        connection = pymysql.connect(
            host=mysql_host,
            user=mysql_user,
            password=mysql_password,
            database=mysql_database,
            port=mysql_port,
            cursorclass=pymysql.cursors.DictCursor  # Esto para obtener los resultados como diccionarios
        )

        with connection.cursor() as cursor:
            # Ejecutar el query
            cursor.execute(query)

            # Obtener los resultados de la consulta
            resultados = cursor.fetchall()

            # Cerrar la conexión
            connection.close()

            # Retornar los resultados
            return resultados
    except Exception as e:
        print("Error al ejecutar la consulta en MariaDB:", e)
        return None


# ----------------------------------------------------- RABBIT ---------------------------------------------------------------


def sendMessageRabbit(topic, jobId, groupId, channel, cnx):

    try:

        # Declara la cola a la que enviarás los mensajes
        channel.queue_declare(queue=topic)

        # Define el mensaje en formato JSON
        mensaje_json = json.dumps({"job_id": jobId, "group_id": groupId})

        # Publica el mensaje en la cola
        #channel.basic_publish(exchange='', routing_key=topic, body=mensaje_json)
        channel.basic_publish(exchange='', routing_key=topic, body=mensaje_json)
        print("Mensaje JSON enviado a la cola.")

  
    except Exception as e:
        print("Connection could not be established: ", e)



# ------------------------------------------------------- MAIN ------------------------------------------------------------------

# Obtener info para conexión a mariadb
topic = None

while(topic == None):
    
    topic = obtenerSourceQueue()
    



canal = ""

conexion = ""

job_id = ""
group_id = ""

mysql_host, mysql_port, mysql_user, mysql_password = ["","","",""]

def callback(ch, method, properties, body):

    global topic

    print("recibe un mensaje")
    mensaje_json = json.loads(body)

    print(mensaje_json)
    
    # Acceder al valor "100" en "job-606-100"
    offset = mensaje_json["group_id"].split("-")[1]

    job_id = mensaje_json["job_id"]
    group_id = mensaje_json["group_id"]

    global mysql_host
    global mysql_port
    global mysql_user
    global mysql_password

    mysql_host, mysql_port, mysql_user, mysql_password = obtenerCNXDataSource(job_id)

    #mysql_host = "localhost"
    #mysql_user = "IC4302"
    #mysql_port = 30001
    #mysql_password = "dev"
    query, grp_size = obtenerQueryGroupSource(job_id)

    destination_queue = obtenerDestinationQueue(job_id)


    # Imprimir el valor obtenido
   

    results = execute_query(query, offset, grp_size)

    actualizar_docs(job_id, group_id, results)

    sendMessageRabbit(destination_queue, job_id, group_id, canal, conexion)


try:
    cnx = pika.BlockingConnection(params)
    print("Connection established successfully.")

    conexion = cnx
    
    channel = cnx.channel()

    canal = channel

    channel.queue_declare(queue=topic)

    channel.basic_consume(
        queue=topic, on_message_callback=callback, auto_ack=True)

    print(' [*] Esperando mensajes. Presiona CTRL+C para salir.')

    channel.start_consuming()
    cnx.close()    
except Exception as e:
    print("Connection could not be established: ", e)
