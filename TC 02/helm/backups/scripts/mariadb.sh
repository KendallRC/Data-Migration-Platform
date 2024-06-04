#!/bin/bash

# Formato de fecha
DATE=$(date '+%Y%m%d%H%M')
mkdir -p /mariadbdump/$DATE

# Actualizar paquetes e instalar perl y MariaDB Client
yum update -y

cat <<EOT > /etc/yum.repos.d/mariadb.repo
[mariadb]
name = MariaDB Repository
baseurl = http://yum.mariadb.org/10.5/centos7-amd64
gpgkey=https://yum.mariadb.org/RPM-GPG-KEY-MariaDB
gpgcheck=1
enabled=1
EOT

yum update -y
yum install -y perl MariaDB-client

# Crear un respaldo de la base de datos
mysqldump --host=$MARIADB_CONNECTION_STRING --port=$MARIADB_PORT -u$MARIADB_USERNAME -p$MARIADB_PASSWORD --databases dev | gzip > /mariadbdump/$DATE/backup.sql.gz

# Subir el respaldo a S3
aws s3 cp /mariadbdump/$DATE s3://$BUCKET_NAME/$BACKUP_PATH/ --recursive
aws s3 ls s3://$BUCKET_NAME/$BACKUP_PATH/

# Eliminar el respaldo local
rm -rf /mariadbdump/$DATE
