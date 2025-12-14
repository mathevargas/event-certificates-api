from pydantic import BaseModel, model_validator


class GerarCertificadoDTO(BaseModel):
    nome: str | None = None
    evento: str | None = None

    idEvento: int | None = None
    email: str | None = None

    @model_validator(mode="after")
    def validar_payload(self):
        ok_antigo = bool(self.nome and self.evento)
        ok_portal = (self.idEvento is not None) and bool(self.email)

        if ok_antigo or ok_portal:
            return self

        raise ValueError("Envie {nome,evento} OU {idEvento,email}")
