#!/bin/sh
set -e

echo "Attente de PostgreSQL..."
until python -c "
import socket, os
s = socket.create_connection(
    (os.environ.get('POSTGRES_HOST', 'localhost'), int(os.environ.get('POSTGRES_PORT', 5432))),
    timeout=1,
)
s.close()
" 2>/dev/null; do
  sleep 1
done
echo "PostgreSQL prêt."

PICCOLO_CONF=core.database python -m piccolo migrations forwards all

exec gunicorn app:app \
  --worker-class uvicorn.workers.UvicornWorker \
  --bind 0.0.0.0:8000 \
  --workers 2 \
  --timeout 60 \
  --access-logfile -
