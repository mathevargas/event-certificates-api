from uuid import uuid4
from app.database import SessionLocal
from app.models.certificado_model import CertificadoModel
from app.utils.pdf_utils import PDFUtils
from app.services.gerador_pdf_service import GeradorPDFService


class CertificadoService:

    def gerar_certificado(self, dto):
        """
        Método simples original (MT).
        Apenas retorna texto, não gera PDF, não salva no banco.
        """
        return {
            "nome": dto.nome,
            "evento": dto.evento,
            "mensagem": f"O participante {dto.nome} participou do evento '{dto.evento}'."
        }

    def validar_certificado(self, codigo: str):
        db = SessionLocal()

        certificado = db.query(CertificadoModel).filter(
            CertificadoModel.codigo == codigo
        ).first()

        db.close()

        if not certificado:
            return {"status": "invalido"}

        return {
            "status": "valido",
            "nome": certificado.nome_participante,
            "evento": certificado.evento,
            "data_emissao": certificado.data_emissao
        }

    def gerar_certificado_pdf(self, dto) -> bytes:
        """
        Gera certificado REAL:
        ✔ cria código único
        ✔ salva no banco
        ✔ gera PDF final com código incluído
        """
        db = SessionLocal()

        # 1) Gera código do certificado
        codigo = uuid4().hex

        # 2) Cria objeto e salva no banco
        certificado = CertificadoModel(
            codigo=codigo,
            nome_participante=dto.nome,
            evento=dto.evento
        )

        db.add(certificado)
        db.commit()
        db.refresh(certificado)

        # 3) Renderiza HTML com código
        html = PDFUtils.render_template(
            nome=dto.nome,
            evento=dto.evento,
            codigo=codigo
        )

        # 4) Converte para PDF (bytes)
        pdf_bytes = GeradorPDFService.gerar_pdf(html)

        # 5) Fecha sessão
        db.close()

        return pdf_bytes, codigo
