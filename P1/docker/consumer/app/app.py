import time
import os
import sys
import pika
from datetime import datetime
from elasticsearch import Elasticsearch
import hashlib
import json
#from prometheus_client import start_http_server, Summary, Counter, Gauge, Histogram, Info, Enum
#import prometheus_client

"""
prometheus_client.REGISTRY.unregister(prometheus_client.GC_COLLECTOR)
prometheus_client.REGISTRY.unregister(prometheus_client.PLATFORM_COLLECTOR)
prometheus_client.REGISTRY.unregister(prometheus_client.PROCESS_COLLECTOR)


processed_docs_count = Counter('processed_messages_count', 'Number of processed docs', ['pod'])

hostname = os.getenv('HOSTNAME')

def callback(ch, method, properties, body):
    processed_docs_count.labels(str(hostname)).inc()
    json_object = json.loads(body)
    resp = client.index(index=ESINDEX, id=hashlib.md5(body).hexdigest(), document=json_object)
    print(resp)
    print(" [x] Received %r" % body)

DATA=os.getenv('DATAFROMK8S')
RABBIT_MQ=os.getenv('RABBITMQ')
RABBIT_MQ_PASSWORD=os.getenv('RABBITPASS')
QUEUE_NAME=os.getenv('RABBITQUEUE')
ESENDPOINT=os.getenv('ESENDPOINT')
ESPASSWORD=os.getenv('ESPASSWORD')
ESINDEX=os.getenv('ESINDEX')

RABBIT_MQ_PASSWORD=os.getenv('RABBITMQ_DEFAULT_PASS')

"""
#client = Elasticsearch("https://"+ESENDPOINT+":9200", basic_auth=("elastic", ESPASSWORD), verify_certs=False)

def callback(ch, method, properties, body):

    print(body)


portRabbit = 5672
hostRabbit = "rabbit-sv"

portRabbit = 31308
hostRabbit = "localhost"


# Configuración de rabbit
credentials = pika.PlainCredentials('IC4302', "dev")

params = pika.ConnectionParameters(host=hostRabbit, port=portRabbit,credentials=credentials)
QUEUE_NAME = "ready51"

connection = pika.BlockingConnection(params)

channel = connection.channel()
channel.queue_declare(queue=QUEUE_NAME)
channel.basic_consume(queue=QUEUE_NAME, on_message_callback=callback, auto_ack=True)
#start_http_server(8000)
print(' [*] Waiting for messages. To exit press CTRL+C')
channel.start_consuming()
