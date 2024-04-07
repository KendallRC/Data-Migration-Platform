import time
import os
import sys
import pika
from prometheus_client import start_http_server, Summary, Counter
import prometheus_client

DATA=os.getenv('DATAFROMK8S')
RABBIT_MQ=os.getenv('RABBITMQ')
RABBIT_MQ_PASSWORD=os.getenv('RABBITPASS')
QUEUE_NAME=os.getenv('RABBITQUEUE')


hostname = os.getenv('HOSTNAME')
created_messages_count = Counter('created_messages_count', 'Created Messages', ['pod'])

credentials = pika.PlainCredentials('user', RABBIT_MQ_PASSWORD)
parameters = pika.ConnectionParameters(host=RABBIT_MQ, credentials=credentials) 
connection = pika.BlockingConnection(parameters)
channel = connection.channel()
channel.queue_declare(queue=QUEUE_NAME)

start_http_server(8000)

while True:
    created_messages_count.labels(hostname).inc()
    localtime = time.localtime()
    result = time.strftime("%I:%M:%S %p", localtime)
    msg = "{\"msg\": \""+result+"\"}"
    channel.basic_publish(exchange='', routing_key=QUEUE_NAME, body=msg)
    print(DATA+" - " +result)
    time.sleep(1)

connection.close()
