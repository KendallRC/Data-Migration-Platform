import os
import json
import time
import pymysql
import os
import pika
from elasticsearch import Elasticsearch
from prometheus_client import Counter, Histogram, generate_latest, start_http_server
import threading
import time
import random


groups_processed_total = Counter('groups_processed_total_MysqlConnector', 'Total number of processed groups (MysqlConnector)')
group_processing_time = Histogram('group_processing_time_seconds_MysqlConnector', 'Processing time of groups in seconds (MysqlConnector)')
total_processing_time = Counter('total_processing_time_seconds_MysqlConnector', 'Total processing time of all groups (MysqlConnector)')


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


# Configuración de Elastic 

ELASTIC_USER = os.getenv('ELASTICSEARCH_USERNAME')
ELASTIC_PASSWORD = os.getenv('ELASTICSEARCH_PASSWORD')
ELASTIC_HOST = os.getenv('ELASTIC-SV')



"""
direccion_cluster = 'http://' + "localhost" + ':30760'


ELASTIC_USER = "IC4302"
ELASTIC_PASSWORD = "dev"
"""

mysql_database = "dev"

credenciales = {'basic_auth': (ELASTIC_USER, ELASTIC_PASSWORD)}

source_queue = None

old_source_queue = ""

old_destination_queue = ""

job_id_actual = ""




# ---------------------------------------------- Funciones de elastic ----------------------------------------------------------



# ------------------------------------------------------ OBTENER SOURCE QUEOUE ---------------------------------------------------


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



# ------------------------------------------------- OBTENER CONEXION DE MARIDB  ---------------------------------------------------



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



# ------------------------------------------------------ OBTENER EL QUERY DE MARIADB ---------------------------------------------------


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



# ------------------------------------------------------ AGREGARLE EL DOCS AL DOCUMENTO  ---------------------------------------------------


def actualizar_docs(job_id, group_id, datos):
        

    exitoso = False

    while(not exitoso):
    # Configura la conexión a Elasticsearch

        try:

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

            # Busca el documento que tenga exactamente el job_id y group_id buscados
            for hit in hits:
                if hit['_source']['job_id'] == job_id and hit['_source']['group_id'] == group_id:
                    
                    doc_id = hit['_id']
                    break
               
            # Actualiza el documento en Elasticsearch para agregar el campo 'docs'
            actualizacion = {
                "doc": {
                    "docs": datos
                }
            }

            
            # Ejecuta la actualización del documento
            es.update(index="groups", id=doc_id, body=actualizacion)

            exitoso = True

        except:
            exitoso = False



# ------------------------------------------------------ DIVIDIR EXPRESIÓN -----------------------------------------------------------


def dividirExpresion(expresion):

    # Guardar las partes separadas en variables diferentes
    try:
        partes = expresion.split("->")
        parte1 = partes[0].strip("%{")  # Eliminar los caracteres "%{" al principio
        print("parte 1 ", parte1)
        nombreTransformacion = parte1.split("->")[0]  # Extraer solo el nombre "transform"
        print("nombre ", nombreTransformacion)
        transformacion = partes[1].strip()
        print(transformacion)
        nombreDestino = partes[2].strip("}%")  # Eliminar el caracter "}" y "%"
        print(nombreDestino)
        
        return parte1, nombreTransformacion, transformacion, nombreDestino
    except:
        return None
    


# ------------------------------------------------------ OBTENER DESTINATION QUEOUE ---------------------------------------------------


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

            parte1, nombreTransformacion, transformacion, nombreDestino = dividirExpresion(destination_queue_value)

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



# ------------------------------------------------------ EJECUTAR EL QUERY EN MARIADB  ---------------------------------------------------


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
        print("Mensaje JSON enviado. ", mensaje_json)
        print("A la cola: ", topic)

  
    except Exception as e:
        print("Connection could not be established: ", e)



# ------------------------------------------------------- MAIN ------------------------------------------------------------------



def callback(ch, method, properties, body):

    start_time = time.time()

    global topic

    mensaje_json = json.loads(body)

    print("recibe un mensaje ", mensaje_json)
    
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

    global old_source_queue

    global source_queue

    global job_id_actual

    global old_destination_queue

    if(job_id != job_id_actual and job_id_actual != ""):

        source_queue = obtenerSourceQueue(job_id)

        if(source_queue != old_source_queue and old_source_queue != ""):

            if(old_destination_queue != "" and destination_queue != old_destination_queue):
            
                sendMessageRabbit(old_destination_queue, job_id, group_id, canal, cnx)

            old_destination_queue = destination_queue

            old_source_queue = source_queue

            job_id_actual = job_id

            cnx.close()

            main(True)        

            return

        if(old_destination_queue != "" and destination_queue != old_destination_queue):
            
            sendMessageRabbit(old_destination_queue, job_id, group_id, canal, cnx)
        
    old_source_queue = source_queue

    # Imprimir el valor obtenido
    job_id_actual = job_id

    results = execute_query(query, offset, grp_size)

    actualizar_docs(job_id, group_id, results)

    
    old_destination_queue = destination_queue
  
    sendMessageRabbit(destination_queue, job_id, group_id, canal, cnx)

    print('The group has been processed!')
    end_time = time.time()
    group_processing_time.observe(end_time - start_time)  # Processing time for each group in seconds
    groups_processed_total.inc()  # Total number of processed groups counter
    total_processing_time.inc(end_time - start_time)



def main(nuevoJob):

    global source_queue
   
    global job_id_actual

    while(source_queue == None or nuevoJob):
        
        source_queue = obtenerSourceQueue(job_id_actual)
     
        if(source_queue != None):
            break
   
    global canal 
    global cnx

    try:

        params = pika.ConnectionParameters(host=RABBIT_HOST, port=portRabbit,credentials=credentials)

        cnx = pika.BlockingConnection(params)
        print("Connection established successfully.")

        channel = cnx.channel()

        canal = channel

        channel.queue_declare(queue=source_queue)

        channel.basic_consume(
            queue=source_queue, on_message_callback=callback, auto_ack=True)

        print(' [*] Esperando mensajes. Presiona CTRL+C para salir.')

        channel.start_consuming()
        cnx.close()   
    except Exception as e:
        print("Connection could not be established: ", e)


def conectarElastic():
    global es 

    direccion_cluster = 'http://' + ELASTIC_HOST + ':9200'
    es = Elasticsearch([direccion_cluster], **credenciales)


start_http_server(8090)


if __name__ == '__main__':
    conectarElastic()
    main(False)
   