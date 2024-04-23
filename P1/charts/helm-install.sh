helm delete application
helm delete bootstrap
helm delete databases
helm delete observability

helm upgrade --install bootstrap
helm upgrade --install application
helm upgrade --install databases databases
helm upgrade --install observability observability