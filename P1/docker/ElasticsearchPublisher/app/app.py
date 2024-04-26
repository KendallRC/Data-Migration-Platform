import json
import os
import time
from elasticsearch import Elasticsearch
from elasticsearch.helpers import bulk
import pika
from prometheus_client import Counter, Histogram, generate_latest, start_http_server


groups_processed_total = Counter('groups_processed_total_ElasticPublisher', 'Total number of processed groups (Elastic)')
group_processing_time = Histogram('group_processing_time_seconds_ElasticPublisher', 'Processing time of groups in seconds (Elastic)')
total_processing_time = Counter('total_processing_time_seconds_ElasticPublisher', 'Total processing time of all groups (Elastic)')

valor_actual = None
old_source_queue = ""


"""
portElastic=30760
hostElastic="localhost"
userElastic="IC4302"
passwordElastic="dev"
"""

def obtenerServidor(es, job_id):
    try:
        if es.indices.exists(index="jobs"):
            if(job_id == None):
              
                res = es.search(index="jobs", body={"query": {"match_all": {}}})
               
            else:
              
                res = es.search(index="jobs", body={"query": {"term": {"job_id": job_id}}})

            if not res['hits']['hits']: 
                print("No se encontraron resultados en el índice 'jobs'")
                time.sleep(5)
                obtenerServidor(es, job_id)
            
            for hit in res['hits']['hits']:
                if 'control_data_source' in hit['_source']:
                    control_data_source = hit['_source']['control_data_source']
                    break

            job_id = res['hits']['hits'][0]['_source']["job_id"]
           
            for hit in res['hits']['hits']:
                job_document = hit['_source']
                if 'data_sources' in job_document:
                    for sources in job_document['data_sources']:
                        if sources.get('name') == control_data_source:
                            url = sources.get('url')
                            puerto = sources.get('port')
                            user = sources.get('usuario')
                            psw = sources.get('password')

                            """
                            url = "http://"+hostElastic
                            puerto = str(portElastic)
                            user = userElastic
                            psw = passwordElastic
                            """
                            
                            break
                if all((url, puerto, user, psw, control_data_source)): 
                    es.close()
                    iniciarProceso(url, puerto, user, psw, job_id)
                    break
                else:
                    print("Alguno de los valores url, puerto, user o psw es None, no se puede iniciar el proceso")
                    time.sleep(5)
                    obtenerServidor(es, job_id)
        else:
            print("El índice 'jobs' no existe")
            time.sleep(5)
            obtenerServidor(es, job_id)
    except ConnectionError as e:
        print("No se pudo establecer la conexión con Elasticsearch:", e)  

def obtenerSourceQueue(es, job_id):
    try:
        if es.indices.exists(index="jobs"):
            res = es.search(index="jobs", body={"query": {"term": {"job_id": job_id}}})
            for hit in res['hits']['hits']:
                job_document = hit['_source']
                if 'stages' in job_document:
                    for stage in job_document['stages']:
                        if stage.get('name') == 'load':
                            if 'source_queue' in stage:
                                source_queue = stage['source_queue']
                                return source_queue
                            break  
        else:
            print("El índice 'jobs' no existe")
            time.sleep(5)
            
    except ConnectionError as e:
        print("No se pudo establecer la conexión con Elasticsearch:", e)
       


def iniciarProceso(url, puerto, user, psw, job_id):
    es = conectarElastic(url, puerto, user, psw)
    try:
        if es.indices.exists(index="jobs"):
            res = es.search(index="jobs", body={"query": {"term": {"job_id": job_id}}})
            for hit in res['hits']['hits']:
                job_document = hit['_source']
                if 'stages' in job_document:
                    for stage in job_document['stages']:
                        if stage.get('name') == 'load':
                            if 'source_queue' in stage:
                                source_queue = stage['source_queue']
                                global old_source_queue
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
    
    channel.basic_consume(
        queue=topic,
        on_message_callback=lambda ch, method, properties, body: callback(
            ch, method, properties, body, es,
            connection, channel, None
        ),
        auto_ack=True
    )
    channel.start_consuming()

  
def callback(ch, method, properties, body, es, connection, channel, destino):
    global valor_actual
    global old_source_queue
    message = json.loads(body.decode())
    job_id = message['job_id']
    group_id = message['group_id']

    # job606 queue1

    # job607 queue1

    source_queue = obtenerSourceQueue(es, job_id)

    start_time = time.time()

    print("\n se recibe el mensaje ", job_id, group_id)
    try:
        if(job_id == valor_actual or valor_actual == None):
          
            if es.indices.exists(index="groups"):
        
                valor_actual = job_id
                indicador = False
                cont = 0
                while(not indicador):
                    cont += 1
    
                    query = {
                            "query": {
                                "term": {"job_id": job_id}
                            },
                        }
                  
                    res = es.search(index='groups', body=query)
                   
                    for hit in res['hits']['hits']:
                     
                        if str(hit['_source']['job_id']) == str(job_id) and str(hit['_source']['group_id']) == str(group_id):
                           
                            indicador = True
                            info = hit['_source']['docs']
                          
                            destino = obtenerDestino(es, job_id)
                            time.sleep(3)
                            for doc in info:
                                destino.index(index=obtenerIndice(es, job_id), body=doc)
                            
                            print("Información almacenada en el índice")
                            indicador = True
                    if(indicador):
                        indicador = False
                        while(not indicador):
                           
                            try:
                                es.delete_by_query(index="groups", body={"query": {"match": {"group_id.keyword": group_id}}})
                              
                                destino.close()
                                indicador = True
                            except:
                                indicador = False

                print("Documentos eliminados del índice 'groups'")
                end_time = time.time()
                group_processing_time.observe(end_time - start_time)  # Processing time for each group in seconds
                groups_processed_total.inc()  # Total number of processed groups counter
                total_processing_time.inc(end_time - start_time)

                old_source_queue = source_queue
                    
            else:
                print("El índice 'groups' no existe")
                time.sleep(5)
                callback(ch, method, properties, body, es, destino)
        else:

            if old_source_queue != source_queue and old_source_queue != "":
                old_source_queue = source_queue
                valor_actual = job_id
                channel.close()
                connection.close()
                obtenerServidor(es, job_id)
            
            valor_actual = job_id
            old_source_queue = source_queue
    except ConnectionError as e:
        print("No se pudo establecer la conexión con Elasticsearch:", e)
        callback(ch, method, properties, body, es, destino)

def obtenerDestino(es, job_id):
    try:
      
        res = es.search(index="jobs", body={"query": {"term": {"job_id": job_id}}})
       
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
                       
                        #conexion = conectarElastic("http://"+hostElastic, str(portElastic), userElastic, passwordElastic)
                        conexion = conectarElastic(sources.get('url'), sources.get('port'), sources.get('usuario'), sources.get('password'))
                        return conexion
    except ConnectionError as e:
        print("No se pudo establecer la conexión con Elasticsearch:", e)
        obtenerDestino(es, job_id)

def obtenerIndice(es, job_id):
    try:
        res = es.search(index="jobs", body={"query": {"term": {"job_id": job_id}}})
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
    except ConnectionError as e:
        print("No se pudo establecer la conexión con Elasticsearch:", e)
        obtenerIndice(es, job_id)
   
def conectarCola():
    RABBIT_MQ_PASSWORD=os.getenv('RABBITMQ_DEFAULT_PASS')
    RABBIT_MQ_USER = os.getenv('RABBITMQ_DEFAULT_USER')
    RABBIT_HOST = os.getenv('RABBIT_MQ')

    portRabbit = 5672

    credentials = pika.PlainCredentials(RABBIT_MQ_USER, RABBIT_MQ_PASSWORD)

    """
    credentials = pika.PlainCredentials("IC4302", "dev")
    RABBIT_HOST = "localhost"
    RABBIT_MQ_USER = "IC4302"
    RABBIT_MQ_PASSWORD = "dev"
    portRabbit = 31308
    """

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
    portElastic = 9200

    """
    direccion_cluster = 'http://' + "localhost" + ':'+str(portElastic)
    
    ELASTIC_HOST = 'localhost'
    ELASTIC_USER = "IC4302"
    ELASTIC_PASSWORD = "dev"
    portElastic = 30760
    """

    es = conectarElastic('http://' + ELASTIC_HOST, str(portElastic), ELASTIC_USER, ELASTIC_PASSWORD)

    obtenerServidor(es, None)

start_http_server(8090)

if __name__ == "main":
    Conectar()
