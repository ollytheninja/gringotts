#!/usr/bin/env sh

gunicorn --bind 0.0.0.0:8000 --workers 3 project.wsgi:application

# The recommended number of Gunicorn workers is typically (2 x $num_cores) + 1,
# where $num_cores is the number of CPU cores available to your container or server.
# This formula helps balance concurrency and resource usage.
