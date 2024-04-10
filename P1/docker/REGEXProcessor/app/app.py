import json
import hashlib
import pika

from elasticsearch import Elasticsearch
from elasticsearch.helpers import bulk

# Configura la conexión con Elasticsearch
es = Elasticsearch(['http://localhost:31547'])  # Reemplaza localhost con la dirección de tu clúster
def obtenerDestinationQueue():
  job_id = 'job98'
  query = {
          "query": {
              "term": {"job_id": job_id}
          },
      }

  resultados = es.search(index='jobs', body=query)
  try:
    
          datos_transformation = resultados["hits"]["hits"][0]["_source"]["stages"][1]["transformation"]
          destination_queue_value = ''
          for transform in datos_transformation:
              if transform.get('name') == 'myregex': 
                  destination_queue_value = transform.get('source_queue')
                  return destination_queue_value



  except Exception as e:
        print("Error al realizar la búsqueda en Elasticsearch:", e)

print(obtenerDestinationQueue())
