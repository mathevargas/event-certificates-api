from jinja2 import Environment, FileSystemLoader
import os

class PDFUtils:

    @staticmethod
    def render_template(nome: str, evento: str, codigo: str) -> str:
        base_path = os.path.dirname(os.path.dirname(__file__))
        templates_path = os.path.join(base_path, "templates")

        env = Environment(loader=FileSystemLoader(templates_path))
        template = env.get_template("certificado_template.html")

        return template.render(
            nome=nome,
            evento=evento,
            codigo=codigo
        )