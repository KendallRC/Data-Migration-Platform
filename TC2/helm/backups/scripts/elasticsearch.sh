#!/bin/bash

# Variables
DATE=$(date '+%Y%m%d%H%M')
BACKUP_DIR="/elasticsearchdump/$DATE"
S3_BUCKET="mongodb-ic4302"
S3_REGION="us-east-2"
S3_BASE_PATH="snapshots"
ES_REPO_NAME="backup"
S3_REPO_NAME="s3_repository"

# Crear directorio de backup
mkdir -p "$BACKUP_DIR"

# Actualizar yum y configurar el repositorio de Elasticsearch
yum update -y
rpm --import https://artifacts.elastic.co/GPG-KEY-elasticsearch 

cat <<EOT > /etc/yum.repos.d/elasticsearch.repo
[elasticsearch]
name=Elasticsearch repository for 8.x packages
baseurl=https://artifacts.elastic.co/packages/8.x/yum
gpgcheck=1
gpgkey=https://artifacts.elastic.co/GPG-KEY-elasticsearch
enabled=1
autorefresh=1
type=rpm-md
EOT

# Instalar Elasticsearch y herramientas necesarias
yum install -y gzip shadow-utils tar elasticsearch

# Esperar a que Elasticsearch se inicie completamente
sleep 60

# Crear repositorio de archivo en Elasticsearch
curl -u "$ELASTICSEARCH_USERNAME:$ELASTICSEARCH_PASSWORD" -X PUT "http://$ELASTICSEARCH_CONNECTION_STRING:$ELASTICSEARCH_PORT/_snapshot/$ES_REPO_NAME" -H 'Content-Type: application/json' -d '{
  "type": "fs",
  "settings": {
    "location": "'"$BACKUP_DIR"'"
  }
}'

# Crear repositorio S3 en Elasticsearch
curl -u "$ELASTICSEARCH_USERNAME:$ELASTICSEARCH_PASSWORD" -X PUT "https://$ELASTICSEARCH_CONNECTION_STRING:$ELASTICSEARCH_PORT/_snapshot/$S3_REPO_NAME" -H 'Content-Type: application/json' --insecure -d'
{
  "type": "s3",
  "settings": {
    "bucket": "'"$S3_BUCKET"'",
    "region": "'"$S3_REGION"'",
    "base_path": "'"$S3_BASE_PATH"'",
    "access_key": "'"$AWS_ACCESS_KEY_ID"'",
    "secret_key": "'"$AWS_SECRET_ACCESS_KEY"'"
  }
}
'

# Crear un snapshot (opcional, si necesitas crear un snapshot después de crear los repositorios)
# curl -u "$ELASTICSEARCH_USERNAME:$ELASTICSEARCH_PASSWORD" -X PUT "http://$ELASTICSEARCH_CONNECTION_STRING:$ELASTICSEARCH_PORT/_snapshot/$ES_REPO_NAME/snapshot_$DATE?wait_for_completion=true"

# Comprimir y subir el backup a S3
tar -czf "/elasticsearchdump/backup_$DATE.tar.gz" -C "$BACKUP_DIR" .
aws s3 cp "/elasticsearchdump/backup_$DATE.tar.gz" "s3://$S3_BUCKET/$S3_BASE_PATH/backup_$DATE.tar.gz"

# Listar los archivos en el bucket de S3
aws s3 ls "s3://$S3_BUCKET/$S3_BASE_PATH/"

# Eliminar el directorio temporal de backup
rm -rf "$BACKUP_DIR"
