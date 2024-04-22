from flask import Flask
from prometheus_client import Counter, Histogram, generate_latest
from flask import Response
import threading
import time
import random

app = Flask(__name__)

groups_processed_total = Counter('groups_processed_total', 'Total number of processed groups')
group_processing_time = Histogram('group_processing_time_seconds', 'Processing time of groups in seconds')
total_processing_time = Counter('total_processing_time_seconds', 'Total processing time of all groups')

# función principal que se encarga de procesar los grupos
def where_the_group_is_processed():
    while True:
        start_time = time.time()
        print("The group is processing...")
        time.sleep(random.uniform(0, 5))  # simulación del procesamiento de cada grupo
        print('The group has been processed!')
        end_time = time.time()
        group_processing_time.observe(end_time - start_time)  # Processing time for each group in seconds
        groups_processed_total.inc()  # Total number of processed groups counter
        total_processing_time.inc(end_time - start_time)

# Iniciar un hilo para ejecutar where_the_group_is_processed
processing_thread = threading.Thread(target=where_the_group_is_processed)
processing_thread.start()

@app.route('/metrics')
def metrics():
    return Response(generate_latest(), mimetype='text/plain')

if __name__ == '__main__':
    app.run(host='localhost', port=8090)
