cd charts/

helm upgrade --install application application

sleep 60

helm upgrade --install observability observability