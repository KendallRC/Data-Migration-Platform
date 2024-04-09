import pika

params = pika.ConnectionParameters(host='localhost', port=40673)

try:
    cnx = pika.BlockingConnection(params)
    print("Connection established successfully.")
    cnx.close()    
except Exception as e:
    print("Connection could not be established: ", e)
