#!/bin/bash

DATE=$(date '+%Y%m%d%H%M')

mkdir -p "/elasticsearchdump/$DATE"

BACKUP_DIR="/elasticsearchdump/$DATE"

yum update -y

rpm --import https://artifacts.elastic.co/GPG-KEY-elasticsearch 

cat <<EOT > /etc/yum.repos.d/elasticsearch.repo
[elasticsearch]
name=Elasticsearch repository for 7.x packages
baseurl=https://artifacts.elastic.co/packages/7.x/yum
gpgcheck=1
gpgkey=https://artifacts.elastic.co/GPG-KEY-elasticsearch
enabled=0
autorefresh=1
type=rpm-md
EOT

yum update -y

yum install -y gzip shadow-utils tar --enablerepo=elasticsearch elasticsearch

curl -X PUT "$ELASTICSEARCH_CONNECTION_STRING:$ELASTICSEARCH_PORT/_snapshot/backup_repository?pretty" -H 'Content-Type: application/json' -u "$ELASTICSEARCH_USER:$ELASTICSEARCH_PASSWORD" -d'
{
 "type": "fs",
 "settings": {
   "location": "'$BACKUP_DIR'"
 }
}'

curl -X PUT "$ELASTICSEARCH_CONNECTION_STRING:$ELASTICSEARCH_PORT/_snapshot/backup_repository/snapshot_$DATE?wait_for_completion=true" -H 'Content-Type:application/json' -u "$ELASTICSEARCH_USER:$ELASTICSEARCH_PASSWORD" -d'
{
  "indices": "_all",
  "ignore_unavailable": true,
  "include_global_state": false
}
'

tar -zcvf "/elasticsearchdump/backup_$DATE.tar.gz" -C "/elasticsearchdump/" "$DATE"

aws s3 cp "/elasticsearchdump/backup_$DATE.tar.gz" "s3://$BUCKET_NAME/$BACKUP_PATH/"

aws s3 ls "s3://$BUCKET_NAME/$BACKUP_PATH/"

rm -rf "$BACKUP_DIR"