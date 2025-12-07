from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime
from app.database import Base


class CertificadoModel(Base):
    __tablename__ = "certificados"

    id = Column(Integer, primary_key=True, autoincrement=True, index=True)
    codigo = Column(String, unique=True, nullable=False, index=True)
    nome_participante = Column(String, nullable=False)
    evento = Column(String, nullable=False)
    data_emissao = Column(DateTime, default=datetime.utcnow, nullable=False)
