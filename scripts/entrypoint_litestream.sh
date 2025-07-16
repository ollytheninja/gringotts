#!/bin/sh

echo ">> STARTING LITESTREAM"

mkdir -p "/database"

litestream restore -if-db-not-exists -if-replica-exists /database/db.sqlite3

python3 manage.py migrate --noinput
#python3 manage.py createcachetable

chmod -R a+rwX "/database"

exec litestream replicate
