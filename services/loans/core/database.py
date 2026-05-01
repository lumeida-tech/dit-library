from piccolo.conf.apps import AppRegistry
from piccolo.engine.postgres import PostgresEngine
from core.settings import settings

DB = PostgresEngine(config={
    "database": settings.POSTGRES_DB,
    "user":     settings.POSTGRES_USER,
    "password": settings.POSTGRES_PASSWORD,
    "host":     settings.POSTGRES_HOST,
    "port":     settings.POSTGRES_PORT,
})

APP_REGISTRY = AppRegistry(apps=[
    "features.loans.piccolo_app",
])
