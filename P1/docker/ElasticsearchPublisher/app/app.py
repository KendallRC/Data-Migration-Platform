import json
import os
import time
from elasticsearch import Elasticsearch
from elasticsearch.helpers import bulk
import pika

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
params = pika.ConnectionParameters(host=RABBIT_HOST, port=portRabbit,credentials=credentials)
connection = pika.BlockingConnection(params)

# Configuración de Elastic 
ELASTIC_USER = os.getenv('ELASTICSEARCH_USERNAME')
ELASTIC_PASSWORD = os.getenv('ELASTICSEARCH_PASSWORD')
ELASTIC_HOST = os.getenv('ELASTIC-SV')
direccion_cluster = 'http://' + ELASTIC_HOST + ':9200'

"""
RABBIT_MQ_USER = "IC4302"
RABBIT_MQ_PASSWORD = "dev"
direccion_cluster = 'http://' + "localhost" + ':30760'
mysql_database = "dev"
ELASTIC_USER = "IC4302"
ELASTIC_PASSWORD = "dev"
"""


credenciales = {'basic_auth': (ELASTIC_USER, ELASTIC_PASSWORD)}
es = Elasticsearch([direccion_cluster], **credenciales)



job_id = ""
valor_actual = ""
index_name = ""
destination_data_source = ""
source_queue = ""
url = ""
puerto = ""
user = ""
psw = ""
# ---------------------------------------------- REVISAR EL INDICE GROUPS -----------------------------------------------------------
def obtenerIndice():
    try:
        res = es.search(index="jobs", body={"query": {"match_all": {}}})
        for hit in res['hits']['hits']:
                job_document = hit['_source']
                if 'stages' in job_document:
                    for stage in job_document['stages']:
                        if stage.get('name') == 'load':
                            if 'index_name' in stage:
                                index_name = stage['index_name']
                            break  
                else:
                    print("No se accede a Stages")
        print(index_name)
        return index_name
    except ConnectionError as e:
        print("No se pudo establecer la conexión con Elasticsearch:", e)
        obtenerIndice()

def obtenerServidor():
    global url
    global puerto
    global user
    global psw
    indicador = False
    while(not indicador):
        try:
            res = es.search(index="jobs", body={"query": {"match_all": {}}})
            for hit in res['hits']['hits']:
                indicador = True
                if 'control_data_source' in hit['_source']:
                    control_data_source = hit['_source']['control_data_source']
                    break
        
            for hit in res['hits']['hits']:
                job_document = hit['_source']
                if 'data_sources' in job_document:
                    for sources in job_document['data_sources']:
                        if sources.get('name') == control_data_source:
                            url = sources.get('url')
                            puerto = sources.get('port')
                            user = sources.get('usuario')
                            psw = sources.get('password')
                            break
            #Conectar a destino y obtener valores del data_sources de elastic
            if(indicador):
                iniciarProceso(url, puerto, user, psw)
        except ConnectionError as e:
            print("No se pudo establecer la conexión con Elasticsearch:", e)
        
        
def obtenerDestino():
    global url
    global puerto
    global user
    global psw
    try:
        res = es.search(index="jobs", body={"query": {"match_all": {}}})
        for hit in res['hits']['hits']:
            job_document = hit['_source']
            if 'stages' in job_document:
                for stage in job_document['stages']:
                    if stage.get('name') == 'load':
                        if 'destination_data_source' in stage:
                            destination_data_source = stage['destination_data_source']
                        break  
        for hit in res['hits']['hits']:
            job_document = hit['_source']
            if 'data_sources' in job_document:
                for sources in job_document['data_sources']:
                    if sources.get('name') == destination_data_source:
                        url = sources.get('url')
                        puerto = sources.get('port')
                        user = sources.get('usuario')
                        psw = sources.get('password')
                        break
        return None
    except ConnectionError as e:
        print("No se pudo establecer la conexión con Elasticsearch:", e)
        obtenerDestino()

def callback(ch, method, properties, body):
    message = json.loads(body.decode())
    job_id = message['job_id']
    group_id = message['group_id']
    global valor_actual
    global es
    global connection
    try:
        if(job_id == valor_actual or valor_actual == ""):
            valor_actual = job_id
            res = es.search(index="groups", body={"query": {"match_all": {}}})
            for hit in res['hits']['hits']:
                if str(hit['_source']['job_id']) == str(job_id) and str(hit['_source']['group_id']) == str(group_id):
                    info = hit['_source']['docs']
                    obtenerDestino()
                    direccion_cluster = url + ':' + puerto
                    credenciales = {'basic_auth': (user, psw)}
                    es = Elasticsearch([direccion_cluster], **credenciales)
                    for doc in info:
                        es.index(index=obtenerIndice(), body=doc)
                    print("Información almacenada en el índice")
            es.delete_by_query(index="groups", body={"query": {"bool": {"must": [{"match": {"job_id": job_id}}, {"match": {"group_id": group_id}}]}}})
            print("Documentos eliminados del índice 'groups'")
        else:
            #connection.close()
            #connection = pika.BlockingConnection(params)
            obtenerServidor()
    except ConnectionError as e:
        print("No se pudo establecer la conexión con Elasticsearch:", e)
        callback(ch, method, properties, body)

def iniciarProceso(url, puerto, user, psw):
    global es
    direccion_cluster = url + ':' + puerto
    credenciales = {'basic_auth': (user, psw)}
    es = Elasticsearch([direccion_cluster], **credenciales)
    try:
        res = es.search(index="jobs", body={"query": {"match_all": {}}})
        for hit in res['hits']['hits']:
            job_document = hit['_source']
            if 'stages' in job_document:
                for stage in job_document['stages']:
                    if stage.get('name') == 'load':
                        if 'source_queue' in stage:
                            source_queue = stage['source_queue']
                            revisar_cola(source_queue)
                        break  
    except ConnectionError as e:
        print("No se pudo establecer la conexión con Elasticsearch:", e)
        iniciarProceso(url, puerto, user, psw)

def revisar_cola(topic):
    channel = connection.channel()
    channel.queue_declare(queue=topic)
    print('Esperando mensajes. Presiona CTRL+C para salir.')

    #channel.basic_consume(queue=topic, on_message_callback=callback, auto_ack=True)

    #channel.start_consuming()
    while True:
        method_frame, header_frame, body = channel.basic_get(queue=topic, auto_ack=True)
        if method_frame:
            callback(None, method_frame, None, body)
            channel.basic_ack(method_frame.delivery_tag)  # Confirmar el mensaje recibido
        else:
            time.sleep(1)  

while(not obtenerServidor()):
    obtenerServidor
