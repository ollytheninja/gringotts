#!/bin/sh


echo ">> STARTING GUNICORN"
gunicorn --bind :8000 --workers "${GUNICORN_WORKERS:-3}" project.wsgi:application
