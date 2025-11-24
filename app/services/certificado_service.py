from app.models.certificado_model import CertificadoModel

class CertificadoService:

    def gerar_certificado(self, dto):
        certificado = CertificadoModel(
            nome=dto.nome,
            evento=dto.evento
        )

        texto_certificado = (
            f"O participante {certificado.nome} participou do evento "
            f"'{certificado.evento}' e concluiu suas atividades com sucesso."
        )

        return {
            "nome": certificado.nome,
            "evento": certificado.evento,
            "certificado_texto": texto_certificado
        }
