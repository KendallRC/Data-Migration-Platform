from elasticsearch import Elasticsearch
import pika
import json

es = Elasticsearch([{'host': 'elastic-stack-service', 'port': 9200}])
print(es.ping())

def callback(ch, method, properties, body):
    print(f" [x] Mensaje recibido: '{body.decode()}'")
    message_data = json.loads(body)
    if 'status' in message_data and message_data['status'] == 'AUGMENTED':
        es.index(index='jobs', body=message_data)
        print(" [x] Mensaje indexado en Elasticsearch.")
    

credit = pika.PlainCredentials(username='admin', password='password')
connection = pika.BlockingConnection(pika.ConnectionParameters(
host='localhost', port=5672, credentials=credit))
channel = connection.channel()
channel.queue_declare(queue='my_queue')
channel.basic_consume(queue='my_queue', on_message_callback=callback, auto_ack=True)

print(' [*] Waiting for messages. To exit press CTRL+C')
channel.start_consuming()
