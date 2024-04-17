

import json

from elasticsearch import Elasticsearch

import pika

import pymysql

ELASTIC_URL = "http://localhost:34983"

RABBIT_PORT = 37383
RABBIT_HOST = 'localhost'
RABBIT_USERNAME = 'IC4302'
RABBIT_PASSWORD = 'dev'

MARIADB_PORT = 3004

def get_source_queue():
    try:
        client = Elasticsearch(ELASTIC_URL)

        query = {"query": {"match_all": {}}}

        result = client.search(index="jobs", body=query)
        
        source_queue =   next((queue['source_queue'] for stage in result['hits']['hits'][0]['_source']['stages']
                        if stage.get('name') == 'transform'
                        for queue in stage.get('transformation', [])
                        if queue.get('type') == 'sql_transform'), None)
        
        client.close()
        
        return source_queue

    except Exception as e:
        print("An error occurred while obtaining the entry queue from Elasticsearch:", e)        
        
        return None
    
def get_destination_queue(): 
    try:
        client = Elasticsearch(ELASTIC_URL)

        query = {"query": {"match_all": {}}}

        result = client.search(index="jobs", body=query)
        
        destination_queue =   next((queue['destination_queue'] for stage in result['hits']['hits'][0]['_source']['stages']
                        if stage.get('name') == 'transform'
                        for queue in stage.get('transformation', [])
                        if queue.get('type') == 'sql_transform'), None)
        
        client.close()
        
        return destination_queue

    except Exception as e:
        print("An error occurred while obtaining the entry queue from Elasticsearch:", e)        
        
        return None
    
           
    
def get_expression():
    try:
        client = Elasticsearch(ELASTIC_URL)

        query = {"query": {"match_all": {}}}

        result = client.search(index="jobs", body=query)

        expression =   next((queue['expression'] for stage in result['hits']['hits'][0]['_source']['stages']
                        if stage.get('name') == 'transform'
                        for queue in stage.get('transformation', [])
                        if queue.get('type') == 'sql_transform'), None)

        client.close()
        
        return expression

    except Exception as e:
        print("An error occurred while obtaining the entry queue from Elasticsearch:", e)        
        
        return None
  
def get_doc_expression():
    try:
        client = Elasticsearch(ELASTIC_URL)

        query = {"query": {"match_all": {}}}

        result = client.search(index="jobs", body=query)

        doc_expression =   next((queue['source_data_source'] for stage in result['hits']['hits'][0]['_source']['stages']
                        if stage.get('name') == 'transform'
                        for queue in stage.get('transformation', [])
                        if queue.get('type') == 'sql_transform'), None)

        client.close()
        
        return doc_expression

    except Exception as e:
        print("An error occurred while obtaining the entry queue from Elasticsearch:", e)        
        
        return None
      
def get_groups_doc(group_id):
    try:
        client = Elasticsearch(ELASTIC_URL)

        query = {"query": {"match_all": {}}}

        result = client.search(index="groups", body=query)

        for source in result['hits']['hits']:
            if (source['_source']['group_id'] == group_id):
                return source['_id'], source['_source']['docs']
                
        client.close()
        
        return None

    except Exception as e:
        print("An error occurred while obtaining the entry queue from Elasticsearch:", e)        
        
        return None

def get_jobs_doc(job_id):
    try:
        client = Elasticsearch(ELASTIC_URL)

        query = {"query": {"match_all": {}}}

        result = client.search(index="jobs", body=query)

        for source in result['hits']['hits']:
            if (source['_source']['job_id'] == job_id):
                return source['_source']
                
        client.close()
        
        return None

    except Exception as e:
        print("An error occurred while obtaining the entry queue from Elasticsearch:", e)        
        
        return None
    
def replace_var(exp, doc_id):
    try:
        values_to_replace = { "field_description": "description", "table": "car", "field_owner": "owner", "doc_field": doc_id }
    
        return exp.format(**values_to_replace).replace('%', '')

    except Exception as e:
        print("An error occurred while processing the expression", e)
        return None
    
def get_description_from_mariadb(exp, doc_id):
    try:
        cnx = pymysql.connect(host='localhost', port=44085, user='IC4302', password='dev', database='dev')

        with cnx.cursor() as cursor:
            sql_query = replace_var(exp, int(doc_id))
            
            cursor.execute(sql_query)

            result = cursor.fetchone()
            
            return result[0]

    except pymysql.Error as e:
        print("Error en la consulta:", e)
    
        return None

    finally:
        cnx.close()

def update_doc_fields(expression, file_id, doc_id):
    description = get_description_from_mariadb(expression, doc_id)

    try:
        client = Elasticsearch(ELASTIC_URL)

        query = {
            "doc": {
                "description": description
                
            }
        }

        result = client.update(index="groups", id=file_id, body=query)

        print(result)

        client.close()
        
    except Exception as e:
        print("An error occurred while obtaining the entry queue from Elasticsearch:", e)
        
def process(job_id, group_id):
    expression = get_expression()
    
    #db_name = get_doc_expression()
    
    job_doc =  get_jobs_doc(job_id)
    
    doc_id, docs =  get_groups_doc(group_id)
        
    for item in docs:
        update_doc_fields(replace_var(expression, item['id']), doc_id, item['id'])
    
def main():
    source_queue = get_source_queue()
    
    credentials = pika.PlainCredentials(RABBIT_USERNAME, RABBIT_PASSWORD)

    params = pika.ConnectionParameters(host=RABBIT_HOST, port=RABBIT_PORT, credentials=credentials)

    try:
        cnx = pika.BlockingConnection(params)
        
        print("Connection established successfully.")
        
        channel = cnx.channel()
        
        channel.queue_declare(queue=source_queue)
        
        def callback(ch, method, properties, body):            
            job_id, group_id = json.loads(body.decode()).values()
            
            #process(job_id, group_id)
            
            msg = { "job_id": job_id, "group_id": group_id}
            
            destination_queue = get_destination_queue()
            
            print(destination_queue)
            
            #channel.basic_publish(exchange='', routing_key='nombre_de_tu_cola', body=msg)

            
            
        channel.basic_consume(queue=source_queue, on_message_callback=callback, auto_ack=True)

        channel.start_consuming()
        
    except Exception as e:
        print("Connection could not be established: ", e)

if __name__ == "__main__":
    main()