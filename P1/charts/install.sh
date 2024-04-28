helm upgrade --install bootstrap bootstrap

helm upgrade --install databases databases

sleep 120

helm upgrade --install application application

helm upgrade --install observability observability
