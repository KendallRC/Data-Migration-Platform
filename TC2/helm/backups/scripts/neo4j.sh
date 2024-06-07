#!/bin/bash

# Formato de fecha
DATE=$(date '+%Y%m%d%H%M')
mkdir -p /neo4jdump/$DATE

# Actualizar paquetes e instalar perl y MariaDB Client
yum update -y
sudo yum install https://dist.neo4j.org/neo4j-java17-adapter.noarch.rpm
##rpm --import https://debian.neo4j.com/neotechnology.gpg.key
#cat << EOF >  /etc/yum.repos.d/neo4j.repo
#[neo4j]
#name=Neo4j RPM Repository
#baseurl=https://yum.neo4j.com/stable/5
#enabled=1
#gpgcheck=1
#EOF
rpm --import https://debian.neo4j.com/neotechnology.gpg.key
cat << EOF >  /etc/yum.repos.d/neo4j.repo
[neo4j]
name=Neo4j RPM Repository
baseurl=https://yum.neo4j.com/stable/5
enabled=1
gpgcheck=1
EOF


yum update -y
yum install neo4j-enterprise-5.20.0 -y

cypher-shell -a neo4j-service -u neo4j -p bitnami1
# Crear un respaldo de la base de datos
neo4j-admin database backup --from=$NEO4J_CONNECTION_STRING --to-path=/neo4jdump/$DATE/ $NEO4J_DATABASE --verbose
# Subir el respaldo a S3
aws s3 cp /neo4jdump/$DATE s3://$BUCKET_NAME/$BACKUP_PATH/ --recursive
aws s3 ls s3://$BUCKET_NAME/$BACKUP_PATH/

# Eliminar el respaldo local
rm -rf /neo4jdump/$DATE
