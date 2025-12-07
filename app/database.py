from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
import os

# EXEMPLO:
# postgresql://usuario:senha@host:porta/banco
DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://postgres:postgres@localhost:5432/certificates_db"
)

engine = create_engine(
    DATABASE_URL,
    echo=False,              # log SQL se quiser debug
    future=True
)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base = declarative_base()

def init_db():
    from app.models.certificado_model import CertificadoModel
    Base.metadata.create_all(bind=engine)
