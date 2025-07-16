#!/bin/sh

python3 manage.py bump_sessions

echo ">> STARTING GUNICORN"
gunicorn --bind :8000 --workers "${GUNICORN_WORKERS:-3}" project.wsgi:application
