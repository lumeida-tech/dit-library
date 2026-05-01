#!/bin/sh
set -e

echo "Attente de PostgreSQL..."
until python -c "
import os, psycopg2
psycopg2.connect(
    dbname=os.environ['POSTGRES_DB'],
    user=os.environ['POSTGRES_USER'],
    password=os.environ['POSTGRES_PASSWORD'],
    host=os.environ.get('POSTGRES_HOST', 'localhost'),
    port=os.environ.get('POSTGRES_PORT', '5432'),
)
" 2>/dev/null; do
  sleep 1
done
echo "PostgreSQL prêt."

python manage.py migrate --noinput
python manage.py collectstatic --noinput --clear

# Créer le superuser admin si défini
if [ -n "$ADMIN_EMAIL" ] && [ -n "$ADMIN_PASSWORD" ]; then
  python manage.py shell -c "
from features.users.models import User, UserRole
if not User.objects.filter(email='$ADMIN_EMAIL').exists():
    User.objects.create_superuser(
        email='$ADMIN_EMAIL',
        password='$ADMIN_PASSWORD',
        first_name='${ADMIN_FIRST_NAME:-Admin}',
        last_name='${ADMIN_LAST_NAME:-DIT}',
        role=UserRole.ADMIN,
    )
    print('Superuser créé : $ADMIN_EMAIL')
"
fi

exec gunicorn core.wsgi:application \
  --bind 0.0.0.0:8000 \
  --workers 2 \
  --timeout 60 \
  --access-logfile -
