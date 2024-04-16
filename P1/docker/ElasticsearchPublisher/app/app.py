import json
import os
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

# Configuración de Elastic 
ELASTIC_USER = os.getenv('ELASTICSEARCH_USERNAME')
ELASTIC_PASSWORD = os.getenv('ELASTICSEARCH_PASSWORD')
ELASTIC_HOST = os.getenv('ELASTIC-SV')
direccion_cluster = 'https://' + ELASTIC_HOST + ':9200'
credenciales = {'basic_auth': (ELASTIC_USER, ELASTIC_PASSWORD)}
es = Elasticsearch([direccion_cluster], **credenciales)
"""
RABBIT_MQ_USER = "IC4302"
RABBIT_MQ_PASSWORD = "dev"
direccion_cluster = 'http://' + "localhost" + ':30760'
mysql_database = "dev"
ELASTIC_USER = "IC4302"
ELASTIC_PASSWORD = "dev"
"""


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
    return index_name

def obtenerServidor():
    res = es.search(index="jobs", body={"query": {"match_all": {}}})
    for hit in res['hits']['hits']:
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
    iniciarProceso(url, puerto, user, psw)


def obtenerDestino():
    res = es.search(index="jobs", body={"query": {"match_all": {}}})
    for hit in res['hits']['hits']:
        if 'control_data_source' in hit['_source']:
            destination_data_source = hit['_source']['destination_data_source']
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

def callback(ch, method, properties, body):
    message = json.loads(body.decode())
    job_id = message['job_id']
    group_id = message['group_id']

    if(job_id != valor_actual):
        res = es.search(index="groups", body={"query": {"match_all": {}}})
        for hit in res['hits']['hits']:
            if hit['_source']['job_id'] == job_id and hit['_source']['group_id'] == group_id:
                info = hit['_source']['docs']
                obtenerDestino()

                direccion_cluster = url + ':' + puerto
                credenciales = {'basic_auth': (user, psw)}
                es = Elasticsearch([direccion_cluster], **credenciales)

                es.index(index=obtenerIndice(), body=info)
                print("Información almacenada en el índice")
    else:
        valor_actual = job_id
        obtenerServidor()


def iniciarProceso(url, puerto, user, psw):
    direccion_cluster = url + ':' + puerto
    credenciales = {'basic_auth': (user, psw)}
    es = Elasticsearch([direccion_cluster], **credenciales)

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

def revisar_cola(topic):
    connection = pika.BlockingConnection(params)
    channel = connection.channel()
    channel.queue_declare(queue=topic)
    channel.basic_consume(queue=topic, on_message_callback=callback, auto_ack=True)
    print('Esperando mensajes. Presiona CTRL+C para salir.')
    channel.start_consuming()

obtenerServidor()
