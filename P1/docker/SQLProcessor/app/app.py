import os
import json
import time
import pymysql
import os
import pika
import re
from elasticsearch import Elasticsearch
from prometheus_client import Counter, Histogram, generate_latest, start_http_server
import threading
import time
import random

groups_processed_total = Counter('groups_processed_total_SQLProcessor', 'Total number of processed groups (SQL PROCESSOR)')
group_processing_time = Histogram('group_processing_time_seconds_SQLProcessor', 'Processing time of groups in seconds (SQL PROCESSOR)')
total_processing_time = Counter('total_processing_time_seconds_SQLProcessor', 'Total processing time of all groups (SQL PROCESSOR)')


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



job_id = ""

job_id_actual = ""

source_queue = ""

old_source_queue = ""

old_destination_queue = ""

sendNewMessage = True
# ------------------------------------------------- FUNCIONES ELASTIC -------------------------------------------------------------



# ------------------------------------------------------ OBTENER SOURCE QUEOUE ---------------------------------------------------
def get_source_queue(job_id):
    try:

        if(job_id ==  None):
            query = {
                "query": {
                    "match_all": {}  # Obtener todos los documentos
                },
                
            }
        else:
            query = {
            "query": {
                "term": {"job_id": job_id}
                },
            }

        result = es.search(index="jobs", body=query)


        try:

            source_queue =   next((queue['source_queue'] for stage in result['hits']['hits'][0]['_source']['stages']
                        if stage.get('name') == 'transform'
                        for queue in stage.get('transformation', [])
                        if queue.get('type') == 'sql_transform'), None)
        
    
        except:
            source_queue = None
        
        
        return source_queue

    except Exception as e:
        print("An error occurred while obtaining the entry queue from Elasticsearch:", e)        
        
        return None
    
# ------------------------------------------------------ OBTENER DESTINATION QUEOUE ---------------------------------------------------

def get_destination_queue(job_id): 
    try:
     
        query = {
          "query": {
              "term": {"job_id": job_id}
          },
        } 
        result = es.search(index="jobs", body=query)
        
        destination_queue = next((queue['destination_queue'] for stage in result['hits']['hits'][0]['_source']['stages']
                        if stage.get('name') == 'transform'
                        for queue in stage.get('transformation', [])
                        if queue.get('type') == 'sql_transform'), None)
        
        return destination_queue

    except Exception as e:
        print("An error occurred while obtaining the entry queue from Elasticsearch:", e)        
        
        return None
    

# ------------------------------------------------ OBTENER EL VALOR DE LA TRANSFORMACION --------------------------------------


def getValueTransformation(job_id, value,name):
  query = {
          "query": {
              "term": {"job_id": job_id}
          },
      }

  resultados = es.search(index='jobs', body=query)
  try:
    
          datos_transformation = resultados["hits"]["hits"][0]["_source"]["stages"][1]["transformation"]
          valor = ''
          for transform in datos_transformation:
              if transform.get('name') == name: 
                  valor = transform.get(value)
                  return valor

  except Exception as e:
        print("Error al realizar la búsqueda en Elasticsearch:", e)


# ------------------------------------------ OBTIENE EL DESTINATION QUEUE CON LAS TRANSFORMACIONES ------------------------------


def getDestinationQueueFinal(job_id, destination_queue):
    patron = r"%{([^->]*)->([^->]*)->([^}]*)}%"
    resultado = re.search(patron,destination_queue)
    destination_queue= resultado.group(3)
    destination_queue= getValueTransformation(job_id,'source_queue',destination_queue)
    return destination_queue
    

# -------------------------------------------- OBTENER EXPRESSION PARA EJECUTAR EN MARIADB ----------------------------------------


def get_expression(job_id):
    try:
     
        query = {
          "query": {
              "term": {"job_id": job_id}
          },
        }

        result = es.search(index="jobs", body=query)

        realizado = False

        while(not realizado):

            try:

                expression =   next((queue['expression'] for stage in result['hits']['hits'][0]['_source']['stages']
                        if stage.get('name') == 'transform'
                        for queue in stage.get('transformation', [])
                        if queue.get('type') == 'sql_transform'), None)
                realizado = True
            except:
                realizado = False

   
        return expression

    except Exception as e:
        print("An error occurred while obtaining the entry queue from Elasticsearch:", e)        
        
        return None


# ------------------------------------------------- OBTENER SOURCE DATA SOURCE ---------------------------------------------


def get_source_data_source(job_id):
    try:
       
        query = {
          "query": {
              "term": {"job_id": job_id}
          },
        }

        result = es.search(index="jobs", body=query)

        data_source =   next((queue['source_data_source'] for stage in result['hits']['hits'][0]['_source']['stages']
                        if stage.get('name') == 'transform'
                        for queue in stage.get('transformation', [])
                        if queue.get('type') == 'sql_transform'), None)

        return data_source

    except Exception as e:
        print("An error occurred while obtaining the entry queue from Elasticsearch:", e)        
        
        return None
    

# ------------------------------------------------- OBTENER DOCUMENTOS DEL GRUPO ---------------------------------------------

def getDocs(group_id):
   
    query = {
          "query": {
             "match": {"group_id.keyword": group_id}
        }
    }
    try:
        resultados = es.search(index='groups', body=query)
        resultados = resultados['hits']['hits'][0]['_source']['docs']
    except:
        resultados = None
   
    return resultados 





# -------------------------------------- REMPLAZA LAS VARIABLES PARA LA CONSULTA EN MARIAD ----------------------------------------

def replace_var(exp, valores, valores_resueltos, doc_id):

   
    try:
        values_to_replace = { valores[0]: valores_resueltos[0], valores[1]: valores_resueltos[1], 
                             valores[2]: valores_resueltos[2], valores[3]: doc_id}

       
        return exp.format(**values_to_replace).replace('%', '')

    except Exception as e:
        print("An error occurred while processing the expression", e)
        return None
    


# -------------------------------------- OBTENER DATOS PARA LA CONSULTA DE MARIADB ----------------------------------------
    

def getDataMariaDB(job_id, value):
  query = {
          "query": {
              "term": {"job_id": job_id}
          },
      }

  resultados = es.search(index='jobs', body=query)
  try:
    
          datos_transformation = resultados["hits"]["hits"][0]["_source"]["stages"][1]["transformation"]
          valor = ''
          for transform in datos_transformation:
              if transform.get('type') == "sql_transform": 
                valor = transform.get(value)
                if(valor == None):
                    valor = transform.get("fields_mapping").get(value)
          
                return valor

  except Exception as e:
        print("Error al realizar la búsqueda en Elasticsearch:", e)



# ----------------------------------------- OBTENER TODOS LOS DATOS DE LA EXPRESION DE MARIADB Y LOS SUSTITUYE ------------------

def getAllDataMariaDB(job_id, expresion):

    valores = getValoresQueryMariaDB(expresion)

    valores_resueltos = []

    for valor in valores:

        valores_resueltos.append(getDataMariaDB(job_id, valor))


    return valores, valores_resueltos

# ------------------------------------------------ OBTENER VALORES DEL QUERY DE MARIADB --------------------------------------

def getValoresQueryMariaDB(expresion):

   
    patron = r'%{([^}]+)}%'

    # Buscar todos los valores entre paréntesis en la cadena
    valores = re.findall(patron, expresion)

    if len(valores) == 0:
        return None

    return valores
  


# -------------------------------------- OBTIENE EL VALOR DE LA COLUMNA EN MARIADB ---------------------------------------------

def get_description_from_mariadb(sql_query):
    try:
        cnx_MariaDB = pymysql.connect(
            host=mysql_host,
            user=mysql_user,
            password=mysql_password,
            database=mysql_database,
            port=mysql_port,
        )
        with cnx_MariaDB.cursor() as cursor:
          #  sql_query = replace_var(exp, int(doc_id))
            
            cursor.execute(sql_query)

            result = cursor.fetchone()

            return result[0]

    except pymysql.Error as e:
        print("Error en la consulta:", e)
    
        return None

    finally:
        cnx_MariaDB.close()


# --------------------------------------------- AÑADIR DATOS AL DOCUMENTO DE ELASTIC -------------------------------------------


def añadirDocElastic(group_id, field_name, documents, valores):

    contador = 0

    for doc in documents:

        doc.update({field_name:valores[contador]})
        contador += 1

    script = {
        "script": 
        {
            "source": "ctx._source.docs = params.docs",
            "params": 
            {
                "docs": documents
            }
        },
        "query": {
             "term": {"group_id.keyword": group_id}
        }
    }
    realizado = False
    while(not realizado):
        try:
            es.update_by_query(index="groups", body=script)
            realizado = True
        except:
            realizado = False
    
   

def obtenerCNXDataSource(job_id, source_data_source):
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




# ----------------------------------------------------- MAIN -------------------------------------------------------------------


def process(job_id, group_id, keyValue, resultValue):

    start_time = time.time()

    expresion = get_expression(job_id)

    db_name = get_source_data_source(job_id)
    
    #job_doc =  get_jobs_doc(job_id)

    docs = None

    while(docs == None):
    
        docs =  getDocs(group_id)

   
    valores = []
    

    global mysql_host
    global mysql_port
    global mysql_user
    global mysql_password

    

    mysql_host, mysql_port, mysql_user, mysql_password = obtenerCNXDataSource(job_id, db_name)
    
    """
    mysql_host = "localhost"
    mysql_port = 30001
    mysql_user = "IC4302"
    mysql_password = "dev"
    """

    for doc in docs:

        query = replace_var(expresion, keyValue, resultValue, doc[resultValue[3]])

        valores.append(get_description_from_mariadb(query))

    
    añadirDocElastic(group_id, resultValue[0], docs, valores)

    print('The group has been processed!')
    end_time = time.time()
    group_processing_time.observe(end_time - start_time)  # Processing time for each group in seconds
    groups_processed_total.inc()  # Total number of processed groups counter
    total_processing_time.inc(end_time - start_time)


# -------------------------------------------------------- ENVIAR MENSAJES A RABBIT ------------------------------------------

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
        print("Mensaje JSON enviado a la cola.", topic)
  
    except Exception as e:
        print("Connection could not be established: ", e)


def callback(ch, method, properties, body): 

        global job_id_actual
                
        job_id, group_id = json.loads(body.decode()).values()

        print("recibe un mensaje")
        print(job_id, group_id)

        global source_queue

        global old_source_queue

        global old_destination_queue

        destination_queue = get_destination_queue(job_id)

        destination_queue = getDestinationQueueFinal(job_id, destination_queue)

        not_message = False

        global sendNewMessage


        if(job_id != job_id_actual and job_id_actual != ""):

            source_queue = get_source_queue(job_id)

            if(source_queue != old_source_queue and old_source_queue != ""):

                if(old_destination_queue != "" and old_destination_queue != destination_queue):

                    sendMessageRabbit(old_destination_queue, job_id, group_id, channel, cnx)
                    old_destination_queue = destination_queue
                    sendNewMessage = False

                job_id_actual = job_id

                old_source_queue = source_queue   

                cnx.close()

                main(job_id)

                not_message = True

                return
            
            if(old_destination_queue != "" and old_destination_queue != destination_queue):
                not_message = True
                sendMessageRabbit(old_destination_queue, job_id, group_id, channel, cnx)

        
        old_destination_queue = destination_queue
        
        old_source_queue = source_queue               
        
        job_id_actual = job_id

        expresion = get_expression(job_id)

        datosMariaDB, datosMariaDBResueltos = getAllDataMariaDB(job_id, expresion)

        process(job_id, group_id, datosMariaDB, datosMariaDBResueltos)

        msg = { "job_id": job_id, "group_id": group_id}

        msg = json.dumps(msg)

        if(not not_message and sendNewMessage):
            sendMessageRabbit(destination_queue, job_id, group_id, channel, cnx)

        sendNewMessage = True
        
    
def main(job_id):

    global source_queue

    source_queue = None

    while(source_queue == None):
        source_queue = get_source_queue(job_id)

    try:

        global channel 
        global cnx
        
        params = pika.ConnectionParameters(host=RABBIT_HOST, port=portRabbit,credentials=credentials)

        cnx = pika.BlockingConnection(params)
        
        print("Connection established successfully.")
        
        channel = cnx.channel()

        channel.queue_declare(queue=source_queue)            
            
        channel.basic_consume(queue=source_queue, on_message_callback=callback, auto_ack=True)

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
    main(None)
    