import pika

parameters = pika.ConnectionParameters(host='localhost', port=40673)

try:
    connection = pika.BlockingConnection(parameters)
    print("Conexión establecida correctamente.")
    connection.close()
except Exception as e:
    print("No se pudo establecer la conexión:", e)
