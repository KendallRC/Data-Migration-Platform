from elasticsearch import Elasticsearch
from elasticsearch.helpers import bulk

es = Elasticsearch(
    ['http://localhost:46063'],
    basic_auth=('elasticsearch', 'elasticsearch')
)

docs = [
    {
        "titulo": "Documento 2",
        "contenido": "Contenido del documento 2",
        "fecha": "2024-06-08"
    },
    {
        "titulo": "Documento 3",
        "contenido": "Contenido del documento 3",
        "fecha": "2024-06-09"
    },
    {
        "titulo": "Documento 4",
        "contenido": "Contenido del documento 4",
        "fecha": "2024-06-10"
    },
    {
        "titulo": "Documento 5",
        "contenido": "Contenido del documento 5",
        "fecha": "2024-06-11"
    },
    {
        "titulo": "Documento 6",
        "contenido": "Contenido del documento 6",
        "fecha": "2024-06-12"
    }
]

action = [
    {
        "_index": "users",
        "_source": doc
    }
    for doc in docs
]

response = bulk(es, action)

print(response)