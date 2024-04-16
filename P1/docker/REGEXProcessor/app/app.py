import json
import hashlib
import pika
import re
from elasticsearch import Elasticsearch
from elasticsearch.helpers import bulk
import os

RABBIT_MQ_PASSWORD=os.getenv('RABBITMQ_DEFAULT_PASS') 
RABBIT_MQ_USER=os.getenv('RABBITMQ_DEFAULT_USER')
RABBIT_MQ=os.getenv('RABBIT_MQ')

# Configura la conexión con RabbitMQ
credit = pika.PlainCredentials(username=RABBIT_MQ_USER, password=RABBIT_MQ_PASSWORD)
connection = pika.BlockingConnection(pika.ConnectionParameters(
    host=RABBIT_MQ, port=5672, credentials=credit))

ELASTIC_USER = os.getenv('ELASTICSEARCH_USERNAME')
ELASTIC_PASSWORD = os.getenv('ELASTICSEARCH_PASSWORD')
ELASTIC_HOST = os.getenv('ELASTIC-SV')
direccion_cluster = 'http://' + ELASTIC_HOST + ':9200'
# Configura la conexión con Elasticsearch

credenciales = {'basic_auth': (ELASTIC_USER, ELASTIC_PASSWORD)}
direccion_cluster = 'https://elastic-sv:9200'
try:
    es = Elasticsearch([direccion_cluster], **credenciales)
except:
    print('Error')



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
  try:
    
          datos_transformation = resultados["hits"]["hits"][0]["_source"]["stages"][1]["transformation"]
          valor = ''
          for transform in datos_transformation:
              if transform.get('type') == 'regex_transform': 
                  valor = transform.get(value)
                  return valor

  except Exception as e:
        print("Error al realizar la búsqueda en Elasticsearch:", e)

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
  try:
          stages = resultados["hits"]["hits"][0]["_source"]["stages"]
          valor = ''
          for stage in stages:
              if stage.get('name') == name: 
                  valor = stage.get(value)
                  return valor

  except Exception as e:
        print("Error al realizar la búsqueda en Elasticsearch:", e)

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
          "query":{"match": {"group_id": group_id}}}
  resultados = es.search(index='groups', body=query)
  resultados = resultados['hits']['hits'][0]['_source']['docs']
  return resultados

'''
Procesa el valor de regex_expression para hacerla usable
'''
def getRegexExpression(regex_expression):
  patron = r"^.* (.*?) .*$"
  resultado = re.search(patron,regex_expression)
  regex_expression= resultado.group(1)
  return regex_expression

'''
Procesa el campo indicado segun la expression de regex que se le pasa
obtiene el group que se le indica y crea un nuevo campo en elasticsearch
para finalizar sube los cambios a elasticsearch
'''
def procesar(group_id, field, field_name, regex_expression, group):
    documents = getDocs(group_id)
    for doc in documents:
      resultado = re.search(regex_expression,doc[field])
      if resultado:
        resultado = resultado.group(int(group))
        doc.update({field_name:resultado})
        print(doc)
      else:
          print('No se ha podido obtener el valor')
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
            "match": {"group_id": group_id}
        }
    }
    es.update_by_query(index="groups", body=script)


'''
Consumer Rabbit
'''
def generateCallback(destination_queue,field,field_name,regex_expression,group,job_id):
    def callback(ch, method, properties, body):
        try:
            split = json.loads(body)
            if split.get('job_id') == job_id:
                print('Mensaje recibido: ',split)
                procesar(split.get('group_id'),field,field_name,regex_expression,group)
                channel2 = connection.channel()
                channel2.queue_declare(queue=destination_queue)
                json_data = {'job_id': split.get('job_id'), "group_id": split.get("group_id")}
                msg = json.dumps(json_data)
                channel2.basic_publish(exchange='',
                                                routing_key=destination_queue,
                                                body=msg)
                print('Mensaje enviado: ', json_data)
            else:
                print('Mensaje recibido: ',split)
                getValores2(split.get('job_id'),split.get('group_id'),destination_queue)
        except: 
            print('')   
    return callback
'''
Funcion que consigue todos los valores para hacer el procesado
'''

def getValores(job_id):
    source_queue= getValueTransformation(job_id,'source_queue')
    regex_config= getValueTransformation(job_id,'regex_config')
    regex_expression= regex_config['regex_expression']
    regex_expression= getRegexExpression(regex_expression)
    group= regex_config['group']   
    field= regex_config['field']  
    destination_queue= getValueTransformation(job_id,'destination_queue')
    destination_queue= getDestinationQueue(job_id,destination_queue)
    field_name= getValueTransformation(job_id,'field_name')
    print('Campo fuente: ',field)      
    print('Nuevo campo: ',field_name)
    
    #rabbit consumer
    if __name__ == "__main__":
        callback = generateCallback(destination_queue,field,field_name,regex_expression,group,job_id)
        callback("ch", "method", "properties", 'body')

    channel = connection.channel()
    channel.queue_declare(queue=source_queue)
    channel.basic_consume(
    queue=source_queue, on_message_callback=callback, auto_ack=True)
    print(' [*] Esperando mensajes. Presiona CTRL+C para salir.')
    channel.start_consuming()
   
def getValores2(job_id,group_id,old_queue):
    source_queue= getValueTransformation(job_id,'source_queue')
    regex_config= getValueTransformation(job_id,'regex_config')
    regex_expression= regex_config['regex_expression']
    regex_expression= getRegexExpression(regex_expression)
    group= regex_config['group']   
    field= regex_config['field']  
    destination_queue= getValueTransformation(job_id,'destination_queue')
    destination_queue= getDestinationQueue(job_id,destination_queue)
    field_name= getValueTransformation(job_id,'field_name')
    print('Campo fuente: ',field)      
    print('Nuevo campo: ',field_name)
    
    procesar(group_id,field,field_name,regex_expression,group)
    channel2 = connection.channel()
    channel2.queue_declare(queue=old_queue)
    json_data = {'job_id': job_id, "group_id": group_id}
    msg = json.dumps(json_data)
    channel2.basic_publish(exchange='',
                                    routing_key=old_queue,
                                    body=msg)
    print('Mensaje enviado: ', json_data)

    #rabbit consumer
    if __name__ == "__main__":
        callback = generateCallback(destination_queue,field,field_name,regex_expression,group,job_id)
        callback("ch", "method", "properties", 'body')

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

verificarIndex()



