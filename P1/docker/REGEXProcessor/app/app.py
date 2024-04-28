import json
import hashlib
import pika
import re
from elasticsearch import Elasticsearch
from elasticsearch.helpers import bulk
import os
import time
from prometheus_client import Counter, Histogram, generate_latest, start_http_server

groups_processed_total = Counter('groups_processed_total_RegexProcessor', 'Total number of processed groups (Regex Processor)')
group_processing_time = Histogram('group_processing_time_seconds_RegexProcessor', 'Processing time of groups in seconds (Regex Processor)')
total_processing_time = Counter('total_processing_time_seconds_RegexProcessor', 'Total processing time of all groups (Regex Processor)')


RABBIT_MQ_PASSWORD=os.getenv('RABBITMQ_DEFAULT_PASS') 
RABBIT_MQ_USER=os.getenv('RABBITMQ_DEFAULT_USER')
RABBIT_MQ=os.getenv('RABBIT_MQ')
portRabbit = 5672

"""
credentials = pika.PlainCredentials("IC4302", "dev")
portRabbit = 31308
RABBIT_MQ = "localhost"
RABBIT_MQ_USER = "IC4302"
RABBIT_MQ_PASSWORD = "dev"
"""



ELASTIC_USER = os.getenv('ELASTICSEARCH_USERNAME')
ELASTIC_PASSWORD = os.getenv('ELASTICSEARCH_PASSWORD')
ELASTIC_HOST = os.getenv('ELASTIC-SV')
direccion_cluster = ''


"""
ELASTIC_HOST = 'localhost'
portElastic=30760
direccion_cluster = 'http://' + ELASTIC_HOST + ':'+str(portElastic)


ELASTIC_USER = "IC4302"
ELASTIC_PASSWORD = "dev"
"""

es = ''
connection = ''
credit = ''
credenciales = ''


job_id_actual= ''
destination_queue_actual= ''
field_actual= ''
field_name_actual= ''
regex_expression_actual= ''
old_source = ''
group_actual = ''
tiempo = 0.2
def conexiones():
    global es,connection, credit,credenciales, direccion_cluster
    # Configura la conexión con Elasticsearch
    direccion_cluster = 'http://' + ELASTIC_HOST + ':9200'
    credenciales = {'basic_auth': (ELASTIC_USER, ELASTIC_PASSWORD)}
    try:
        es = Elasticsearch([direccion_cluster], **credenciales)
    except:
        print('Error')
    # Configura la conexión con RabbitMQ
    credit = pika.PlainCredentials(username=RABBIT_MQ_USER, password=RABBIT_MQ_PASSWORD)
    connection = pika.BlockingConnection(pika.ConnectionParameters(
    host=RABBIT_MQ, port=portRabbit, credentials=credit))
'''
Obtiene el valor indicado en value, este valor debe estar ubicado en un transformation de tipo regex_transform
'''
def getValueTransformation(job_id, value):
    query = {
            "query": {
                "term": {"job_id": job_id}
            },
        }

    resultados = es.search(index='jobs', body=query)
    datos_transformation = resultados["hits"]["hits"][0]["_source"]["stages"][1]["transformation"]
    valor = ''
    for transform in datos_transformation:
        if transform.get('type') == 'regex_transform': 
            valor = transform.get(value)
            return valor

'''
Obtiene el valor indicado en value, este valor debe estar ubicado en stages y el name del stage tiene
que coincidir con el parametro name
'''
def getValueStage(job_id, value, name):
    query = {
            "query": {
                "term": {"job_id": job_id}
            },
        }

    resultados = es.search(index='jobs', body=query)
    stages = resultados["hits"]["hits"][0]["_source"]["stages"]
    valor = ''
    for stage in stages:
        if stage.get('name') == name: 
            valor = stage.get(value)
            return valor

'''
Hace el proceso necesario para obtener el destination_queue
'''
def getDestinationQueue(job_id, destination_queue):
  patron = r"%{(.*?)}%"
  resultado = re.search(patron,destination_queue)
  destination_queue= resultado.group(1)
  destination_queue= getValueStage(job_id,'source_queue',destination_queue)
  return destination_queue

'''
Devuelve todos los docs pertenecientes al group_id
'''
def getDocs(group_id):
  query = {
          "query": {
             "match": {
            "group_id.keyword": group_id
        }
        }}
  resultados = es.search(index='groups', body=query)
  print(resultados['hits']['hits'][0]['_source']['group_id'])
  resultados = resultados['hits']['hits'][0]['_source']['docs']
  return resultados

'''
Procesa el valor de regex_expression para hacerla usable
'''
def getRegexExpression(regex_expression):
  patron = r"^.* (.*?) .*$"
  resultado = re.search(patron,regex_expression)
  regex_expression= resultado.group(1)
  regex_expression = regex_expression.replace(" ", "")
  return regex_expression


'''
Actualiza los documentos
'''
def updateDoc(documents,regex_expression,field,group,field_name):
    for doc in documents:
                resultado = re.search(regex_expression,doc[field])
                if resultado:
                    resultado = resultado.group(int(group))
                    doc.update({field_name:resultado})
                else:
                    return None
    print('Documentos procesados:' ,documents)
    return documents

'''
Procesa el campo indicado segun la expression de regex que se le pasa
obtiene el group que se le indica y crea un nuevo campo en elasticsearch
para finalizar sube los cambios a elasticsearch
'''
def procesar(group_id, field, field_name, regex_expression, group):
    start_time = time.time()
    global tiempo
    condicion = True
    documents = ''
    while condicion:
        try:
            documents = getDocs(group_id)
            documents = updateDoc(documents,regex_expression,field,group,field_name)
            condicion = False
        except:
            print('Esperando la creacion del documento')
            time.sleep(tiempo)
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
    condicion = True
    while condicion:
        try:
            es.update_by_query(index="groups", body=script)
            condicion = False
        except:
            print('Esperando a que se actualice el documento')
            time.sleep(tiempo)
    end_time = time.time()
    group_processing_time.observe(end_time - start_time)  # Processing time for each group in seconds
    groups_processed_total.inc()  # Total number of processed groups counter
    total_processing_time.inc(end_time - start_time)


'''
Consumer Rabbit
'''

def callback(ch, method, properties, body):
        global job_id_actual,field_actual,field_name_actual,regex_expression_actual,group_actual,destination_queue_actual
        field = field_actual
        field_name = field_name_actual
        regex_expression = regex_expression_actual
        group = group_actual
        split = 0
        try:
            split = json.loads(body)
        except Exception as e: 
            print('error',e) 
        if(split != 0):    
            if split.get('job_id') == job_id_actual:
                print('Mensaje recibido: ',split)
                procesar(split.get('group_id'),field,field_name,regex_expression,group)
                channel4 = connection.channel()
                channel4.queue_declare(queue=destination_queue_actual)
                json_data = {'job_id': split.get('job_id'), "group_id": split.get("group_id")}
                msg = json.dumps(json_data)
                channel4.basic_publish(exchange='',
                                                routing_key=destination_queue_actual,
                                                body=msg)
                print('Mensaje enviado: ', json_data)
                
                
            else:
                print('Mensaje recibido: ',split)
                getValores2(split.get('job_id'),split.get('group_id'),destination_queue_actual)
        

'''
Funcion que consigue todos los valores para hacer el procesado
'''

def getValores(job_id):
    global job_id_actual,destination_queue_actual,field_actual,field_name_actual,regex_expression_actual,group_actual 
    global old_source
    job_id_actual = job_id
    
    valor = 'regex_expression'
    regex_config= getValueTransformation(job_id,'regex_config')
    regex_expression= getValueTransformation(job_id,valor)
    if regex_expression == None:
        regex_expression = regex_config[valor]
    source_queue= getValueTransformation(job_id,'source_queue')
    regex_config= getValueTransformation(job_id,'regex_config')
    regex_expression= regex_config['regex_expression']
    regex_expression= getRegexExpression(regex_expression)
    group= regex_config['group']   
    field= regex_config['field']  
    destination_queue= getValueTransformation(job_id,'destination_queue')
    destination_queue= getDestinationQueue(job_id,destination_queue)
    field_name= getValueTransformation(job_id,'field_name')
    print('source queue',source_queue)
    print('destination queue',destination_queue)
    print('expresion', regex_expression)
    print('Campo fuente: ',field)      
    print('Nuevo campo: ',field_name)
    destination_queue_actual = destination_queue
    field_actual = field
    field_name_actual= field_name 
    regex_expression_actual = regex_expression
    group_actual = group
    #rabbit consumer
    old_source = source_queue
    channel = connection.channel()
    channel.queue_declare(queue=source_queue)
    channel.basic_consume(
    queue=source_queue, on_message_callback=callback, auto_ack=True)
    print(' [*] Esperando mensajes. Presiona CTRL+C para salir.')
    channel.start_consuming()



def getValores2(job_id,group_id,old_queue):
    global connection,old_source
    global job_id_actual,destination_queue_actual,field_actual,field_name_actual,regex_expression_actual,group_actual
    job_id_actual = job_id
    condicion = True
    source_queue=''
    while condicion:
        try:
            source_queue= getValueTransformation(job_id,'source_queue')
            regex_config= getValueTransformation(job_id,'regex_config')
            regex_expression= regex_config['regex_expression']
            regex_expression= getRegexExpression(regex_expression)
            group= regex_config['group']   
            field= regex_config['field']  
            destination_queue= getValueTransformation(job_id,'destination_queue')
            destination_queue= getDestinationQueue(job_id,destination_queue)
            field_name= getValueTransformation(job_id,'field_name')
            condicion = False
        except:
            print('esperando la creacion del Job')
            
    print('source queue',source_queue)
    print('destination queue',destination_queue)
    print('expresion', regex_expression)
    print('Campo fuente: ',field)      
    print('Nuevo campo: ',field_name)
    procesar(group_id,field,field_name,regex_expression,group)
    destination_queue_actual = destination_queue
    field_actual = field
    field_name_actual= field_name 
    regex_expression_actual = regex_expression
    group_actual = group
    channel2 = connection.channel()
    channel2.queue_declare(queue=old_queue)
    json_data = {'job_id': job_id, "group_id": group_id}
    msg = json.dumps(json_data)
    channel2.basic_publish(exchange='',
                                    routing_key=old_queue,
                                    body=msg)
    print(old_queue,'Mensaje enviado: ', json_data)
    
    channel3 = connection.channel()
    channel3.queue_declare(queue=destination_queue)
    channel3.basic_publish(exchange='',
                                    routing_key=destination_queue,
                                    body=msg)    
    print(destination_queue,'Mensaje enviado: ', json_data)
   
    if old_source != source_queue:
    #rabbit consumer 
        old_source = source_queue
        connection.close()
        connection = pika.BlockingConnection(pika.ConnectionParameters(
        host=RABBIT_MQ, port=portRabbit, credentials=credit))
        channel = connection.channel()
        channel.queue_declare(queue=source_queue)
        channel.basic_consume(
        queue=source_queue, on_message_callback=callback, auto_ack=True)
        print(' [*] Esperando mensajes. Presiona CTRL+C para salir.')
        channel.start_consuming()


'''
Verifica que exista el indice jobs
'''
def verificarIndex():    
    index_name = "jobs"
    # Tiempo de espera entre cada verificación (en segundos)
    sleep = 5
    query = {
        "query": {
            "match_all": {}  # Obtener todos los documentos
        }
    }
    # Ciclo para verificar si el índice ha sido creado
    continuar = True
    while continuar:
        
        if es.indices.exists(index=index_name):
        
            resultado = es.search(index=index_name, body=query)
      
            if resultado["hits"]["total"]["value"] > 0:
                job_id = resultado["hits"]["hits"][0]["_source"]["job_id"]
                getValores(job_id)
                continuar = False

start_http_server(8090)


if __name__ == '__main__':
    conexiones()
    verificarIndex()


