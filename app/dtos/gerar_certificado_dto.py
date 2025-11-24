from pydantic import BaseModel

class GerarCertificadoDTO(BaseModel):
    nome: str
    evento: str
