import os

from sqlalchemy import URL, create_engine
from sqlalchemy.orm import sessionmaker


def create_database_engine(prefix="DB"):
    names = ("HOST", "PORT", "NAME", "USER", "PASSWORD")
    settings = {
        name: os.environ.get(f"{prefix}_{name}")
        for name in names
    }
    missing = [
        f"{prefix}_{name}"
        for name in names
        if not settings[name]
    ]

    if missing:
        raise RuntimeError(
            "Set these environment variables: " + ", ".join(missing)
        )

    url = URL.create(
        drivername="postgresql+psycopg",
        username=settings["USER"],
        password=settings["PASSWORD"],
        host=settings["HOST"],
        port=int(settings["PORT"]),
        database=settings["NAME"],
    )

    return create_engine(url, pool_pre_ping=True)


def create_session_factory(engine):
    return sessionmaker(bind=engine, expire_on_commit=False)