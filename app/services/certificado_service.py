from uuid import uuid4
from app.database import SessionLocal
from app.models.certificado_model import CertificadoModel
from app.utils.pdf_utils import PDFUtils
from app.services.gerador_pdf_service import GeradorPDFService


class CertificadoService:

    def gerar_certificado(self, dto):
        nome, evento = self._normalizar(dto)
        return {
            "nome": nome,
            "evento": evento,
            "mensagem": f"O participante {nome} participou do evento '{evento}'."
        }

    def validar_certificado(self, codigo: str):
        db = SessionLocal()
        try:
            certificado = db.query(CertificadoModel).filter(
                CertificadoModel.codigo == codigo
            ).first()

            if not certificado:
                return {"status": "invalido"}

            return {
                "status": "valido",
                "nome": certificado.nome_participante,
                "evento": certificado.evento,
                "data_emissao": certificado.data_emissao
            }
        finally:
            db.close()

    def gerar_certificado_pdf(self, dto) -> tuple[bytes, str]:
        """
        ✔ cria código único
        ✔ salva no banco
        ✔ gera PDF final com código incluído
        """
        nome, evento = self._normalizar(dto)

        db = SessionLocal()
        try:
            codigo = uuid4().hex

            certificado = CertificadoModel(
                codigo=codigo,
                nome_participante=nome,
                evento=evento
            )

            db.add(certificado)
            db.commit()
            db.refresh(certificado)

            html = PDFUtils.render_template(
                nome=nome,
                evento=evento,
                codigo=codigo
            )

            pdf_bytes = GeradorPDFService.gerar_pdf(html)
            return pdf_bytes, codigo
        finally:
            db.close()

    def _normalizar(self, dto) -> tuple[str, str]:
        """
        Aceita:
        - {nome, evento}
        - {idEvento, email}  (vindo do portal)
        """
        nome = (getattr(dto, "nome", None) or "").strip()
        evento = (getattr(dto, "evento", None) or "").strip()

        if nome and evento:
            return nome, evento

        email = (getattr(dto, "email", None) or "").strip()
        id_evento = getattr(dto, "idEvento", None)

        nome = nome or (email or "Participante")
        evento = evento or (f"Evento {id_evento}" if id_evento is not None else "Evento")

        return nome, evento
