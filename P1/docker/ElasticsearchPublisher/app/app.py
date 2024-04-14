import json
from elasticsearch import Elasticsearch
from elasticsearch.helpers import bulk
import pika

params = pika.ConnectionParameters(host='localhost', port=31609)
topic = "extract"

# Configurar la conexión a Elasticsearch
es = Elasticsearch(['http://localhost:32013'])  # Reemplaza localhost con la dirección de tu clúster

# Mantener un registro de los IDs de documentos ya procesados
documentos_procesados = set()

# ---------------------------------------------- REVISAR EL INDICE GROUPS -----------------------------------------------------------
def obtenerIndice(res):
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
"""
def obtenerServidor():
    res = es.search(index="jobs", body={"query": {"match_all": {}}})
    for hit in res['hits']['hits']:
        if 'control_data_source' in hit['_source']:
            control_data_source = hit['_source']['control_data_source']
            print("Valor de control_data_source:", control_data_source)
        else:
            print("El campo 'control_data_source' no está presente en este documento.")

    for hit in res['hits']['hits']:
            job_document = hit['_source']
            if 'stages' in job_document:
                for stage in job_document['stages']:
                    if stage.get('name') == 'load':
                        if 'destination_data_source' in stage:
                            destination_data_source = stage['destination_data_source']
                        break  
            else:
                print("No se accede a Stages")
"""

def callback(ch, method, properties, body):
    message = json.loads(body.decode())
    job_id = message['job_id']
    group_id = message['group_id']

    res = es.search(index="groups", body={"query": {"match_all": {}}})
    for hit in res['hits']['hits']:
        if hit['_source']['job_id'] == job_id and hit['_source']['group_id'] == group_id:
            info = hit['_source']['docs']
            es.index(index=obtenerIndice(res), body=info)
            print("Información almacenada en el índice")

def iniciarProceso():
    while True:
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
    #credit = pika.PlainCredentials(username='user', password='NloKtcYvlAfdJg7q')
    #connection = pika.BlockingConnection(pika.ConnectionParameters(
    #host='localhost', port=5672, credentials=credit))

    connection = pika.BlockingConnection(pika.ConnectionParameters('localhost'))
    channel = connection.channel()
    channel.queue_declare(queue=topic)
    channel.basic_consume(queue=topic, on_message_callback=callback, auto_ack=True)
    print('Esperando mensajes. Presiona CTRL+C para salir.')
    channel.start_consuming()

iniciarProceso()
