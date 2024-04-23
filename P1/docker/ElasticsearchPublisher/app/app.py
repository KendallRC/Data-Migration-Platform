import json
import os
import time
from elasticsearch import Elasticsearch
from elasticsearch.helpers import bulk
import pika

def obtenerServidor(es):
    try:
        if es.indices.exists(index="jobs"):
            res = es.search(index="jobs", body={"query": {"match_all": {}}})

            if not res['hits']['hits']: 
                print("No se encontraron resultados en el índice 'jobs'")
                time.sleep(5)
                obtenerServidor(es)
            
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
                if all((url, puerto, user, psw, control_data_source)): 
                    es.close()
                    iniciarProceso(url, puerto, user, psw)
                    break
                else:
                    print("Alguno de los valores url, puerto, user o psw es None, no se puede iniciar el proceso")
                    time.sleep(5)
                    obtenerServidor(es)
        else:
            print("El índice 'jobs' no existe")
            time.sleep(5)
            obtenerServidor(es)
    except ConnectionError as e:
        print("No se pudo establecer la conexión con Elasticsearch:", e)  

def iniciarProceso(url, puerto, user, psw):
    es = conectarElastic(url, puerto, user, psw)
    try:
        if es.indices.exists(index="jobs"):
            res = es.search(index="jobs", body={"query": {"match_all": {}}})
            for hit in res['hits']['hits']:
                job_document = hit['_source']
                if 'stages' in job_document:
                    for stage in job_document['stages']:
                        if stage.get('name') == 'load':
                            if 'source_queue' in stage:
                                source_queue = stage['source_queue']
                                revisar_cola(source_queue, es)
                            break  
        else:
            print("El índice 'jobs' no existe")
            time.sleep(5)
            iniciarProceso(url, puerto, user, psw)
    except ConnectionError as e:
        print("No se pudo establecer la conexión con Elasticsearch:", e)
        iniciarProceso(url, puerto, user, psw)

def revisar_cola(topic, es):
    connection, channel = conectarCola() 
    channel.queue_declare(queue=topic)
    print('Esperando mensajes')

    while True:
        method_frame, header_frame, body = channel.basic_get(queue=topic, auto_ack=True)
        if method_frame:
            callback(None, method_frame, None, body, es, None, connection, channel)
            channel.basic_ack(method_frame.delivery_tag) 
        else:
            time.sleep(1)  

def callback(ch, method, properties, body, es, valor_actual, connection, channel):
    message = json.loads(body.decode())
    job_id = message['job_id']
    group_id = message['group_id']
    try:
        if(job_id == valor_actual or valor_actual == None):
            if es.indices.exists(index="groups"):
                valor_actual = job_id
                res = es.search(index="groups", body={"query": {"match_all": {}}})
                for hit in res['hits']['hits']:
                    if str(hit['_source']['job_id']) == str(job_id) and str(hit['_source']['group_id']) == str(group_id):
                        info = hit['_source']['docs']
                        destino = obtenerDestino(es)
                        for doc in info:
                            destino.index(index=obtenerIndice(es), body=doc)
                        print("Información almacenada en el índice")
                es.delete_by_query(index="groups", body={"query": {"bool": {"must": [{"match": {"job_id": job_id}}, {"match": {"group_id": group_id}}]}}})
                destino.close()
                print("Documentos eliminados del índice 'groups'")
            else:
                print("El índice 'groups' no existe")
                time.sleep(5)
                callback(ch, method, properties, body, es, valor_actual)
        else:
            channel.close()
            connection.close()
            obtenerServidor(es)
    except ConnectionError as e:
        print("No se pudo establecer la conexión con Elasticsearch:", e)
        callback(ch, method, properties, body, es, valor_actual)

def obtenerDestino(es):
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
                        conexion = conectarElastic(sources.get('url'), sources.get('port'), sources.get('usuario'), sources.get('password'))
                        return conexion
    except ConnectionError as e:
        print("No se pudo establecer la conexión con Elasticsearch:", e)
        obtenerDestino()

def obtenerIndice(es):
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
   
def conectarCola():
    RABBIT_MQ_PASSWORD=os.getenv('RABBITMQ_DEFAULT_PASS')
    RABBIT_MQ_USER = os.getenv('RABBITMQ_DEFAULT_USER')
    RABBIT_HOST = os.getenv('RABBIT_MQ')

    portRabbit = 5672
    credentials = pika.PlainCredentials(RABBIT_MQ_USER, RABBIT_MQ_PASSWORD)
    params = pika.ConnectionParameters(host=RABBIT_HOST, port=portRabbit,credentials=credentials)
    connection = pika.BlockingConnection(params)
    channel = connection.channel()

    return connection, channel

def conectarElastic(url, puerto, user, psw):
    direccion_cluster = url + ':' + puerto
    credenciales = {'basic_auth': (user, psw)}

    while True:
        es = Elasticsearch([direccion_cluster], **credenciales)
        if es.ping():
            print("Conexión exitosa a Elasticsearch")
            return es
        else:
            print("No se pudo conectar a Elasticsearch")
            time.sleep(5)

def Conectar():
    ELASTIC_USER = os.getenv('ELASTICSEARCH_USERNAME')
    ELASTIC_PASSWORD = os.getenv('ELASTICSEARCH_PASSWORD')
    ELASTIC_HOST = os.getenv('ELASTIC-SV')

    es = conectarElastic('http://' + ELASTIC_HOST, '9200', ELASTIC_USER, ELASTIC_PASSWORD)

    obtenerServidor(es)

Conectar()

