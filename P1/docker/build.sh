sudo docker login

# ElasticPublisher
#------------------------------------------------------
cd ElasticsearchPublisher

docker build -t manuelcalero27/elastic-publisher .

sudo docker push manuelcalero27/elastic-publisher

cd ..
#------------------------------------------------------
# MySQLConnector
cd MySQLConnectors

docker build -t manuelcalero27/mysql-connector .

sudo docker push manuelcalero27/mysql-connector

cd ..
#------------------------------------------------------
# Orchestator
cd Orchestator

docker build -t manuelcalero27/orquestador .

sudo docker push manuelcalero27/orquestador
# SQLProcessor
cd SQLProcessor

docker build -t manuelcalero27/sql-processor .

sudo docker push manuelcalero27/sql-processor
#------------------------------------------------------
cd ..
# REGEXProcessor
cd REGEXProcessor

docker build -t bamd/regex-processor:lastest .

sudo docker push bamd/regex-processor:lastest
#------------------------------------------------------
cd ..
# Prometheus
cd Prometheus

docker build -t kendallrc/prometheus .

sudo docker push kendallrc/prometheus

cd ..
