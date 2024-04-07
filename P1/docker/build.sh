#!/bin/bash
docker login
cd consumer
docker build -t nereo08/demo-consumer .
docker push nereo08/demo-consumer

cd ../producer

docker build -t nereo08/demo-producer .
docker push nereo08/demo-producer