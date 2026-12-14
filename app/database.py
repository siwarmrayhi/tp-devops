"""Connexion BD : PostgreSQL si DATABASE_URL est fournie, SQLite sinon."""
import os

from sqlalchemy import Column, Float, Integer, String, create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./local.db")

connect_args = {"check_same_thread": False} if DATABASE_URL.startswith("sqlite") else {}

engine = create_engine(DATABASE_URL, connect_args=connect_args, pool_pre_ping=True)
SessionLocal = sessionmaker(bind=engine, autoflush=False)
Base = declarative_base()


class Produit(Base):
    """Table produits du catalogue."""
    __tablename__ = "produits"
    id = Column(Integer, primary_key=True)
    nom = Column(String(100), nullable=False)
    prix_ht = Column(Float, nullable=False)
    stock = Column(Integer, default=0)


def get_session():
    """Une session par requete HTTP, toujours fermee a la fin."""
    session = SessionLocal()
    try:
        yield session
    finally:
        session.close()
