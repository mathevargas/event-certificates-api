from fastapi import APIRouter, Depends
from fastapi.responses import StreamingResponse, JSONResponse

from app.dtos.gerar_certificado_dto import GerarCertificadoDTO
from app.services.certificado_service import CertificadoService
from app.security.deps import auth_required


router = APIRouter(prefix="/certificados", tags=["Certificados"])

service = CertificadoService()


# 🔒 Protegido — precisa token
@router.post("/gerar", dependencies=[Depends(auth_required)])
def gerar_certificado(data: GerarCertificadoDTO):
    return service.gerar_certificado(data)


# 🔓 PÚBLICO — valida certificado sem token
@router.get("/validar/{codigo}")
def validar_certificado(codigo: str):
    return service.validar_certificado(codigo)


# 🔒 Protegido — gera PDF real e retorna também o código
@router.post("/gerar-pdf", dependencies=[Depends(auth_required)])
def gerar_certificado_pdf(data: GerarCertificadoDTO):

    pdf_bytes, codigo = service.gerar_certificado_pdf(data)

    headers = {
        "Content-Disposition": f"attachment; filename=certificado_{codigo}.pdf"
    }

    # retorna PDF no body + código no header
    response = StreamingResponse(
        content=iter([pdf_bytes]),
        media_type="application/pdf",
        headers=headers
    )

    # ➜ além do PDF, também devolve o código na resposta JSON (facilidade para o portal)
    return JSONResponse(
        content={
            "codigo": codigo,
            "mensagem": "Certificado Gerado com Sucesso! Baixe o PDF no navegador."
        },
        status_code=200,
        headers=headers
    )
