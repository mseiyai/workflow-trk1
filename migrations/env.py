from alembic import context

from backend.database import create_database_engine
from backend.models import Base


if context.is_offline_mode():
    raise RuntimeError("This lesson configures online migrations only.")


engine = create_database_engine()

try:
    with engine.connect() as connection:
        context.configure(
            connection=connection,
            target_metadata=Base.metadata,
            compare_type=True,
            compare_server_default=True,
        )

        with context.begin_transaction():
            context.run_migrations()
finally:
    engine.dispose()
