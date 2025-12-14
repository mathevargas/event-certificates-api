from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import StreamingResponse
from app.dtos.gerar_certificado_dto import GerarCertificadoDTO
from app.services.certificado_service import CertificadoService
from app.security.deps import auth_required
import io

router = APIRouter(prefix="/certificados", tags=["Certificados"])
service = CertificadoService()


@router.post("/gerar", dependencies=[Depends(auth_required)])
def gerar_certificado(data: GerarCertificadoDTO):
    try:
        print(f"[CERT] POST /certificados/gerar | payload={data.model_dump()}")
        return service.gerar_certificado(data)
    except Exception as e:
        print(f"[CERT][ERRO] /gerar -> {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/validar/{codigo}")
def validar_certificado(codigo: str):
    try:
        print(f"[CERT] GET /certificados/validar/{codigo}")
        return service.validar_certificado(codigo)
    except Exception as e:
        print(f"[CERT][ERRO] /validar -> {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/gerar-pdf", dependencies=[Depends(auth_required)])
def gerar_certificado_pdf(data: GerarCertificadoDTO):
    """
    Endpoint usado pelo Portal:
    POST /certificados/gerar-pdf
    Body: { "idEvento": 1, "email": "x@y.com" }
    Retorna: PDF (application/pdf)
    Headers:
      - Content-Disposition
      - X-Certificado-Codigo  (pra facilitar o front)
    """
    try:
        print(f"[CERT] POST /certificados/gerar-pdf | payload={data.model_dump()}")

        pdf_bytes, codigo = service.gerar_certificado_pdf(data)

        if not pdf_bytes:
            raise HTTPException(status_code=400, detail="PDF vazio/erro ao gerar certificado.")
        if not codigo:
            raise HTTPException(status_code=500, detail="Código do certificado não gerado.")

        headers = {
            "Content-Disposition": f'attachment; filename="certificado_{codigo}.pdf"',
            "X-Certificado-Codigo": str(codigo),
        }

        return StreamingResponse(
            io.BytesIO(pdf_bytes),
            media_type="application/pdf",
            headers=headers,
        )

    except HTTPException:
        raise
    except Exception as e:
        print(f"[CERT][ERRO] /gerar-pdf -> {e}")
        raise HTTPException(status_code=500, detail=str(e))
