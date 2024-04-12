from elasticsearch import Elasticsearch
from elasticsearch.helpers import bulk
import time
import pymysql
import pika
import json


portRabbit = 5672
hostRabbit = "rabbit-sv"

#portRabbit = 30957
#hostRabbit = "localhost"

# Configuración de rabbit
credentials = pika.PlainCredentials('IC4302', "dev")

params = pika.ConnectionParameters(host=hostRabbit, port=portRabbit,credentials=credentials)

#params = pika.ConnectionParameters(host='localhost', port=30957)
topic = "extract"

# Configurar la conexión a Elasticsearch
#es = Elasticsearch(['http://localhost:31220'])  # Reemplaza localhost con la dirección de tu clúster
es = Elasticsearch(['http://elastic-sv:9200'])  # Reemplaza localhost con la dirección de tu clúster

# Mantener un registro de los IDs de documentos ya procesados
documentos_procesados = set()

listaMensajes = []

# ---------------------------------------------- REVISAR EL INDICE JOBS -----------------------------------------------------------

def revisarIndiceJobs():
    while True:
        # Consultar el índice 'jobs' buscando nuevos documentos
        res = es.search(index="jobs", body={"query": {"match_all": {}}})

       
        # Procesar los documentos nuevos que no se hayan procesado antes
        for hit in res['hits']['hits']:
            documento = hit['_source']  # Obtener el documento completo
            documento_id = hit['_id']

            if documento_id not in documentos_procesados:
                # Realizar el proceso necesario para el nuevo documento
                actualizar_estado(documento_id)
                documentos_procesados.add(documento_id)
                
                proceso_nuevo_documento(documento)
        
        # Esperar antes de la próxima revisión
        time.sleep(10)  # Esperar 10 segundos antes de revisar de nuevo

# --------------------------------------------- ACTUALIZAR ESTADO DEL JOB --------------------------------------------------------


def actualizar_estado(documento_id):
    # Actualizar el estado del documento a "In-Progress"
    es.update(index="jobs", id=documento_id, body={"doc": {"status": "In-Progress"}})



def proceso_nuevo_documento(documento):
    # Imprimir el documento completo para verificar su estructura
  
    # Obtener el valor de root.source.data_source
    data_source = documento.get('source', {}).get('data_source')
    query = documento.get('source', {}).get('expression')
    group_size = int(documento.get('source', {}).get('grp_size'))
    job_id =  documento.get('job_id')

    # Obtener la lista de data_sources que coincidan con data_source
    data_sources_list = [source for source in documento.get('data_sources', []) if source.get('name') == data_source]

     # Obtener los valores del primer data source coincidente
    primer_data_source = data_sources_list[0]
    host = primer_data_source.get('url')
    port = primer_data_source.get('port')
    user = primer_data_source.get('usuario')
    password = primer_data_source.get('password')

    total_registros = int(execute_query(host, user, port, password, query))


    resultado = total_registros / group_size

    if resultado.is_integer():
       
        cantGroups = int(resultado)
    else:
       
        cantGroups = int(resultado) + 1
        
 
    setDocumentsElastic(cantGroups, group_size, job_id)

    global listaMensajes

    for mensage in listaMensajes:
      
        sendMessagesRabbit(mensage["job_id"], mensage["group_id"])

    listaMensajes = []

    


    

def execute_query(mysql_host, mysql_user, mysql_port, mysql_password, query):

    #mysql_host = "localhost"
    #mysql_user = "IC4302"
    #mysql_port = 30001
    #mysql_password = "dev"

    query = f"SELECT COUNT(1) FROM ({query})" f" AS subconsulta"

    # Configurar la conexión a la base de datos MariaDB
    try:
        connection = pymysql.connect(
            host=mysql_host,
            user=mysql_user,
            password=mysql_password,
            port=int(mysql_port),
            database="dev"
        )

        with connection.cursor() as cursor:
            # Ejecutar el query
            cursor.execute(query)

            # Obtener los resultados de la consulta
            resultados = cursor.fetchall()

            # Cerrar la conexión
            connection.close()

            # Retornar los resultados
            return resultados[0][0]
    except Exception as e:
        print("Error al ejecutar la consulta en MariaDB:", e)
        return None


def setDocumentsElastic(cantGroups, group_size, job_id):

    offset = 0


    for i in range(cantGroups):

        group_id = job_id + "-" + str(offset)

        documento = { 
            "job_id": job_id,
            "group_id": group_id
        }
        
        offset += group_size
        
        # Preparar el dato en el formato adecuado para la inserción masiva (bulk)
        acciones = [
            {
                "_op_type": "index",  # Tipo de operación: index para insertar
                "_index": "groups",     # Nombre del índice
                "_source": documento  # Documento a insertar
            }
        ]

       

        # Insertar el documento en el índice
        bulk(es, acciones)

        global listaMensajes

        listaMensajes.append({"job_id": job_id, "group_id": group_id})

        

        

def sendMessagesRabbit(job_id, group_id):
    # Establece los parámetros de conexión

    try:
        # Establece la conexión
        cnx = pika.BlockingConnection(params)
        print("Connection established successfully.")

        # Crea un canal de comunicación
        channel = cnx.channel()

        # Declara la cola a la que enviarás los mensajes
        channel.queue_declare(queue=topic)

        # Define el mensaje en formato JSON
        mensaje_json = json.dumps({"job_id": job_id, "group_id": group_id})

        # Publica el mensaje en la cola
      #  channel.basic_publish(exchange='', routing_key=topic, body=mensaje_json)
        channel.basic_publish(exchange='', routing_key=topic, body=mensaje_json)
        print("Mensaje JSON enviado a la cola.", mensaje_json )

        # Cierra la conexión
        cnx.close()
    except Exception as e:
        print("Connection could not be established: ", e)

    


revisarIndiceJobs()


