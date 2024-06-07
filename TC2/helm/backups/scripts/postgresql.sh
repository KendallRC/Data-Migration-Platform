#!/bin/bash

echo 'Backing up data...'
# Define a data atual
DATE=$(date '+%Y%m%d%H%M')

mkdir -p "/postgresqldump/$DATE"

yum update -y

cat <<EOT > /etc/yum.repos.d/pgdg.repo
[pgdg15]
name=PostgreSQL 15 for RHEL/CentOS 7 - x86_64
baseurl=https://download.postgresql.org/pub/repos/yum/15/redhat/rhel-7-x86_64
enabled=1
gpgcheck=0
gpgkey=https://ftp.postgresql.org/pub/repos/yum/keys/PGDG-RPM-GPG-KEY-RHEL7
EOT

yum install -y gzip postgresql15-server 

yum update -y

export PGPASSWORD="$POSTGRESQL_PASSWORD"
export PGDATABASE="$POSTGRESQL_DATABASE"

pg_dump --host="$POSTGRESQL_CONNECTION_STRING" \
           --port="$POSTGRESQL_PORT" \
           --username="$POSTGRESQL_USERNAME" \
           --format=plain | gzip > "/postgresqldump/$DATE/backup.sql.gz"

aws s3 cp "/postgresqldump/$DATE" "s3://$BUCKET_NAME/$BACKUP_PATH/" --recursive

aws s3 ls "s3://$BUCKET_NAME/$BACKUP_PATH/"

rm -rf "/postgresqldump/$DATE"

echo 'Recovering data...'

sleep 60

aws s3 cp "s3://$BUCKET_NAME/$BACKUP_PATH/backup.sql.gz" "/postgresqldump/$DATE/backup.sql.gz"

gzip -d "/postgresqldump/$DATE/backup.sql.gz"

psql --host="$POSTGRESQL_CONNECTION_STRING" \
     --port="$POSTGRESQL_PORT" \
     --username="$POSTGRESQL_USERNAME" \
     --dbname="$POSTGRESQL_DATABASE" \
     --file="/postgresqldump/$DATE/backup.sql"
