import os
import psycopg2
from flask import current_app, g
from helpers.application import app
from sqlalchemy import create_engine
from sqlalchemy.engine import URL
from sqlalchemy.orm import sessionmaker




#DATABASE = 'censoescolar.db'


def get_connection():
    conn = getattr(g, '_database', None)
    if conn is None:
      conn = g._database = psycopg2.connect(
            host=os.getenv("DB_HOST"),
            port=os.getenv("DB_PORT"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD", os.getenv("DB_PASS")),
            database=os.getenv("DB_NAME")
        )
    return conn


def get_session():
    session = getattr(g, "_sqlalchemy_session", None)
    if session is None:
        engine = current_app.extensions.get("sqlalchemy_engine")
        if engine is None:
            url = URL.create(
                "postgresql+psycopg2",
                username=os.getenv("DB_USER"),
                password=os.getenv("DB_PASSWORD", os.getenv("DB_PASS")),
                host=os.getenv("DB_HOST"),
                port=int(os.getenv("DB_PORT")) if os.getenv("DB_PORT") else None,
                database=os.getenv("DB_NAME"),
            )
            engine = create_engine(url, pool_pre_ping=True)
            current_app.extensions["sqlalchemy_engine"] = engine

        session_factory = sessionmaker(bind=engine, expire_on_commit=False)
        session = g._sqlalchemy_session = session_factory()
    return session


@app.teardown_appcontext
def close_connection(exception):
    conn = getattr(g, '_database', None)
    if conn is not None:
        conn.close()


@app.teardown_appcontext
def close_session(exception):
    session = getattr(g, "_sqlalchemy_session", None)
    if session is not None:
        if exception is not None:
            session.rollback()
        session.close()





