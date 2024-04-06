import pika
import requests
import json
import time
from elasticsearch import Elasticsearch
es = Elasticsearch()
while not es.indices.exists(index='job'):
    time.sleep(1)

url = "http://api.biorxiv.org/covid19/0"
response = requests.get(url)
doc_id = 1
res = es.get(index='job', id=doc_id)

if response.status_code == 200:
    # Convertir la respuesta JSON en un diccionario de Python
    data = json.loads(response.text)
    job_data = res['_source']
    jobId = job_data.get('jobId')
    pageSize = job_data.get('pageSize')
    sleeps = job_data.get('sleep')
    # Obtener el valor de "total" dentro de "messages" y dividirlo por "pageSize"
    num_splits = data["messages"][0]["total"] / pageSize
else:
    print("Error al obtener el JSON:", response.status_code)
    exit()

try:
    credit = pika.PlainCredentials(username='admin', password='password')
    connection = pika.BlockingConnection(pika.ConnectionParameters(
    host='localhost', port=5672, credentials=credit))
    channel = connection.channel()
    channel.queue_declare(queue='my_queue')
except Exception as e:
    print("Error al conectarse a Rabbit", e)
    pass

counter = 0

for splitNumber in range(1, int(num_splits) + 1):
    message = {
        "jobId": jobId,
        "pageSize": pageSize,
        "sleep": sleeps,
        "splitNumber": splitNumber
    }
    msg = json.dumps(message)

    channel.basic_publish(exchange='',
                        routing_key='my_queue',
                        body=msg)

    print(f" [x] Mensaje enviado: '{msg}'")

connection.close()