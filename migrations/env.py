import os
import sys
from logging.config import fileConfig

from sqlalchemy import engine_from_config, pool
from alembic import context

# 👉 Ajoute le chemin du dossier parent au sys.path pour que 'app' soit trouvable
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

# 👇 Import après le path setup
from app import create_app
from app.models import db

# Crée l'application Flask
app = create_app()

# Configure Alembic avec le contexte Flask
with app.app_context():
    # Alembic config object
    config = context.config

    # Configure le logging Alembic
    import os
    config_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'alembic.ini')
    fileConfig(config_path)



    # Injecte l'URL de la base depuis la config Flask
    config.set_main_option('sqlalchemy.url', app.config['SQLALCHEMY_DATABASE_URI'])

    # Meta pour détecter les changements
    target_metadata = db.metadata

    def run_migrations_offline():
        """Migrations en mode 'offline' (sans DB connectée)."""
        context.configure(
            url=app.config['SQLALCHEMY_DATABASE_URI'],
            target_metadata=target_metadata,
            literal_binds=True,
            dialect_opts={"paramstyle": "named"},
        )

        with context.begin_transaction():
            context.run_migrations()

    def run_migrations_online():
        """Migrations en mode 'online' (avec DB connectée)."""
        connectable = engine_from_config(
            config.get_section(config.config_ini_section),
            prefix='sqlalchemy.',
            poolclass=pool.NullPool,
        )

        with connectable.connect() as connection:
            context.configure(
                connection=connection,
                target_metadata=target_metadata
            )

            with context.begin_transaction():
                context.run_migrations()

    # Lance le bon mode
    if context.is_offline_mode():
        run_migrations_offline()
    else:
        run_migrations_online()
