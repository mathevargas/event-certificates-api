from fastapi import APIRouter
from app.dtos.gerar_certificado_dto import GerarCertificadoDTO
from app.services.certificado_service import CertificadoService

router = APIRouter(prefix="/certificados", tags=["Certificados"])

service = CertificadoService()

@router.post("/gerar")
def gerar_certificado(data: GerarCertificadoDTO):
    """
    Gera um certificado simples usando nome + evento.
    """
    return service.gerar_certificado(data)
