from weasyprint import HTML

class GeradorPDFService:

    @staticmethod
    def gerar_pdf(html: str) -> bytes:
        """
        Recebe HTML renderizado, gera PDF em memória e retorna bytes.
        """
        pdf_bytes = HTML(string=html).write_pdf()
        return pdf_bytes
