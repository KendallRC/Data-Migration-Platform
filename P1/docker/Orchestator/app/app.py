from elasticsearch import Elasticsearch
from elasticsearch.helpers import bulk
import time
import pymysql
import pika
import json
import os
from prometheus_client import Counter, Histogram, generate_latest, start_http_server
import threading
import time
import random

groups_processed_total = Counter('groups_processed_total_Orquestador', 'Total number of processed groups (Orquestador)')
group_processing_time = Histogram('group_processing_time_seconds_Orquestador', 'Processing time of groups in seconds (Orquestador)')
total_processing_time = Counter('total_processing_time_seconds_Orquestador', 'Total processing time of all groups (Orquestador)')

portRabbit = 5672
RABBIT_MQ_PASSWORD=os.getenv('RABBITMQ_DEFAULT_PASS')
RABBIT_MQ_USER = os.getenv('RABBITMQ_DEFAULT_USER')
RABBIT_HOST = os.getenv('RABBIT_MQ')

"""
credentials = pika.PlainCredentials("IC4302", "dev")
portRabbit = 31308
RABBIT_HOST = "localhost"
RABBIT_MQ_USER = "IC4302"
RABBIT_MQ_PASSWORD = "dev"
"""



credentials = pika.PlainCredentials(RABBIT_MQ_USER, RABBIT_MQ_PASSWORD)





# Configuración de Elastic 

ELASTIC_USER = os.getenv('ELASTICSEARCH_USERNAME')
ELASTIC_PASSWORD = os.getenv('ELASTICSEARCH_PASSWORD')
ELASTIC_HOST = os.getenv('ELASTIC-SV')



"""
RABBIT_MQ_USER = "IC4302"
RABBIT_MQ_PASSWORD = "dev"

direccion_cluster = 'http://' + "localhost" + ':30760'



mysql_database = "dev"
ELASTIC_USER = "IC4302"
ELASTIC_PASSWORD = "dev"
"""

mysql_database = "dev"



credenciales = {'basic_auth': (ELASTIC_USER, ELASTIC_PASSWORD)}


job_id_actual = ""

old_topic = ""


#es = Elasticsearch([cadena_conexion])  # Reemplaza localhost con la dirección de tu clúster

# Mantener un registro de los IDs de documentos ya procesados
documentos_procesados = set()

listaMensajes = []

# ---------------------------------------------- REVISAR EL INDICE JOBS -----------------------------------------------------------

def revisarIndiceJobs():
    

    while True:
        # Consultar el índice 'jobs' buscando nuevos documentos
        res = es.search(index="jobs", body={"query": {"match_all": {}}})

       
        # Procesar los documentos nuevos que no se hayan procesado antes
        for hit in res['hits']['hits']:
            documento = hit['_source']  # Obtener el documento completo
            documento_id = hit['_id']
            job_id = hit['_source']['job_id']

            if documento_id not in documentos_procesados:

                global topic

                global old_topic

                topic = obtenerDestinationQueue(job_id)
                
                # Realizar el proceso necesario para el nuevo documento
                actualizar_estado(documento_id)
                
                documentos_procesados.add(documento_id)
                
                proceso_nuevo_documento(documento, job_id)

                global job_id_actual

                job_id_actual = job_id

                old_topic = topic
                
        
        # Esperar antes de la próxima revisión
        time.sleep(10)  # Esperar 10 segundos antes de revisar de nuevo

# --------------------------------------------- ACTUALIZAR ESTADO DEL JOB --------------------------------------------------------


def actualizar_estado(documento_id):
    # Actualizar el estado del documento a "In-Progress"
    es.update(index="jobs", id=documento_id, body={"doc": {"status": "In-Progress"}})



# ------------------------------------------------------ FUNCION PRINCIPAL  ---------------------------------------------------


def getCantidadGroups(total_registros, group_size):

    try:

        resultado = total_registros / group_size

        if resultado.is_integer():
        
            cantGroups = int(resultado)
        else:
        
            cantGroups = int(resultado) + 1
    
        return cantGroups

    except:

        return None

def proceso_nuevo_documento(documento, job_id):
    # Imprimir el documento completo para verificar su estructura
  
    # Obtener el valor de root.source.data_source
    data_source = documento.get('source', {}).get('data_source')
    query = documento.get('source', {}).get('expression')
    group_size = int(documento.get('source', {}).get('grp_size'))
    job_id =  documento.get('job_id')

    # Obtener la lista de data_sources que coincidan con data_source
    data_sources_list = [source for source in documento.get('data_sources', []) if source.get('name') == data_source]

     # Obtener los valores del primer data source coincidente
    primer_data_source = data_sources_list[0]
    host = primer_data_source.get('url')
    port = primer_data_source.get('port')
    user = primer_data_source.get('usuario')
    password = primer_data_source.get('password')

    """
    host = "localhost"
    port = 30001
    user = "IC4302"
    password = "dev"
    """

    total_registros = int(execute_query(host, user, port, password, query))

    cantGroups = getCantidadGroups(total_registros, group_size)

    
    setDocumentsElastic(cantGroups, group_size, job_id)

    global listaMensajes


    if(job_id_actual != "" and job_id_actual != job_id):

        if(old_topic != "" and old_topic != topic):
            sendMessagesRabbit(old_topic, listaMensajes[0]["job_id"], listaMensajes[0]["group_id"])

    for mensage in listaMensajes:
      
        sendMessagesRabbit(topic, mensage["job_id"], mensage["group_id"])
        

    listaMensajes = []

    


# ------------------------------------------------------ OBTENER DESTINATION QUEOUE ---------------------------------------------------


def obtenerDestinationQueue(job_id):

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

    

# ------------------------------------------------------ EJECUTAR EL QUERY DE MARIADB ---------------------------------------------------


def execute_query(mysql_host, mysql_user, mysql_port, mysql_password, query):

   
    query = f"SELECT COUNT(1) FROM ({query})" f" AS subconsulta"

    # Configurar la conexión a la base de datos MariaDB
    try:
        connection = pymysql.connect(
            host=mysql_host,
            user=mysql_user,
            password=mysql_password,
            port=int(mysql_port),
            database="dev"
        )

        with connection.cursor() as cursor:
            # Ejecutar el query
            cursor.execute(query)

            # Obtener los resultados de la consulta
            resultados = cursor.fetchall()

            # Cerrar la conexión
            connection.close()

            # Retornar los resultados
            return resultados[0][0]
    except Exception as e:
        print("Error al ejecutar la consulta en MariaDB:", e)
        return None


# ------------------------------------------------------ ENVIAR DOCUMENTOS A ELASTIC  ---------------------------------------------------


def setDocumentsElastic(cantGroups, group_size, job_id):
    
    offset = 0

    global listaMensajes

    for i in range(cantGroups):

        start_time = time.time()

        exitoso = False

        while(not exitoso):

            try:

                group_id = job_id + "-" + str(offset)

                documento = { 
                    "job_id": job_id,
                    "group_id": group_id
                }
                
                offset += group_size
                
                # Preparar el dato en el formato adecuado para la inserción masiva (bulk)
                acciones = [
                    {
                        "_op_type": "index",  # Tipo de operación: index para insertar
                        "_index": "groups",     # Nombre del índice
                        "_source": documento  # Documento a insertar
                    }
                ]

            

                # Insertar el documento en el índice
                bulk(es, acciones)
                exitoso = True

                listaMensajes.append({"job_id": job_id, "group_id": group_id})
            
            except:
                exitoso = False

        print('The group has been processed!')
        end_time = time.time()
        group_processing_time.observe(end_time - start_time)  # Processing time for each group in seconds
        groups_processed_total.inc()  # Total number of processed groups counter
        total_processing_time.inc(end_time - start_time)


# ------------------------------------------------------ ENVIAR MENSAJES A RABBIT  ---------------------------------------------------

        

def sendMessagesRabbit(topic, job_id, group_id):
    # Establece los parámetros de conexión

    try:
        # Establece la conexión
        cnx = pika.BlockingConnection(params)
        print("Connection established successfully.")

        # Crea un canal de comunicación
        channel = cnx.channel()

        # Declara la cola a la que enviarás los mensajes
        channel.queue_declare(queue=topic)

        # Define el mensaje en formato JSON
        mensaje_json = json.dumps({"job_id": job_id, "group_id": group_id})

        # Publica el mensaje en la cola
      #  channel.basic_publish(exchange='', routing_key=topic, body=mensaje_json)
        channel.basic_publish(exchange='', routing_key=topic, body=mensaje_json)
        print("Mensaje JSON enviado.", mensaje_json )
        print("Mensaje JSON enviado a la cola.", topic)

        # Cierra la conexión
        cnx.close()
    except Exception as e:
        print("Connection could not be established: ", e)


def conectarElastic(direccion_cluster, credenciales):

    global es 

    es = Elasticsearch([direccion_cluster], **credenciales)

    
start_http_server(8090)

if __name__ == '__main__':
    global params
    direccion_cluster = 'http://' + ELASTIC_HOST + ':9200'
    params = pika.ConnectionParameters(host=RABBIT_HOST, port=portRabbit,credentials=credentials)
    conectarElastic(direccion_cluster, credenciales)
    revisarIndiceJobs()


