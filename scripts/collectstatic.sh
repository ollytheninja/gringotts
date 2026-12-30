#!/bin/sh
set -e

mkdir -p staticfiles
python3 manage.py collectstatic --no-input
