CERTIFICATES API — Serviço de Geração Básica de Certificados (Python + FastAPI)

Este microserviço é responsável por gerar certificados simples a partir do nome do participante e do evento.
Faz parte da arquitetura de microserviços do Sistema de Eventos.

1. Objetivo

Permitir a geração local de certificados simples:

Receber dados de participante e evento via DTO

Criar um objeto CertificadoModel

Retornar uma resposta JSON

Manter estrutura modular (Controller → DTO → Service → Model)

A parte avançada (PDF, templates HTML, integrações) será implementada posteriormente.

2. Tecnologias Utilizadas
Tecnologia	Finalidade
Python 3.10+	Linguagem
FastAPI	Backend REST
Pydantic	Validação de DTOs
Uvicorn	Servidor ASGI
Jinja2 (posterior)	Templates HTML para certificados
WeasyPrint (posterior)	Geração de PDF

Importante: esta etapa não possui geração real de PDF.

3. Estrutura do Projeto
CERTIFICATES-API-PYTHON/
│
├── app/
│   ├── controllers/
│   │     └── certificado_controller.py
│   ├── dtos/
│   │     └── gerar_certificado_dto.py
│   ├── models/
│   │     └── certificado_model.py
│   ├── services/
│   │     └── certificado_service.py
│   ├── templates/
│   │     └── certificado_template.html     (não utilizado nesta fase)
│   └── utils/                              (vazio nesta fase)
│
├── main.py
└── README.md

4. Fluxo de Geração de Certificado (fase atual)

Controller recebe o DTO

DTO valida os campos (nome + evento)

Service cria o objeto CertificadoModel

Response JSON é retornada ao cliente

Sem PDF e sem template nesta etapa.

5. Endpoints
5.1 Gerar certificado simples

POST /certificados/gerar

Request:

{
  "nome": "João Silva",
  "evento": "Semana Acadêmica"
}


Response:

{
  "nome": "João Silva",
  "evento": "Semana Acadêmica",
  "mensagem": "Certificado gerado com sucesso."
}


O retorno poderá ser ajustado na fase avançada pelo time responsável.

6. Componentes Implementados
Controller — certificado_controller.py

Recebe o DTO

Chama o Service

Retorna resposta JSON

DTO — gerar_certificado_dto.py

Validação via Pydantic

Campos obrigatórios: nome, evento

Model — certificado_model.py

Representação simples do certificado

Apenas nome e evento

Service — certificado_service.py

Cria instância do certificado

Implementação mínima

Sem PDF nesta fase

7. Segurança (Fase Atual)

API sem autenticação

Não há JWT

Não há perfis

Não há integração com Auth API

A segurança será aplicada posteriormente pelo time (padrão de microserviços).

8. Executando Localmente

Instalar dependências mínimas:

pip install fastapi uvicorn


Rodar API:

uvicorn main:app --reload --port 8001

9. Testes via Postman
1) Gerar certificado
POST http://127.0.0.1:8001/certificados/gerar


Body JSON:

{
  "nome": "João Silva",
  "evento": "Workshop de Sistemas"
}

10. Documentação Swagger

A documentação automática da API pode ser acessada em:

Swagger UI

http://localhost:8001/docs


Redoc UI

http://localhost:8001/redoc


11. Status do Microserviço
Feature	Status
DTO básico	✔️
Controller básico	✔️
Model simples	✔️
Service simples	✔️
PDF	🔜 feito pelo EZ
Templates	🔜 feito pelo EZ
Integração Auth/Events	🔜 posterior
Segurança	🔜 posterior
12. Próximas Etapas (EZ)

Templates HTML via Jinja2

Geração de PDF via WeasyPrint

StreamingResponse com download

Integração com Auth API

Integração com Events API

Ajuste no retorno JSON (status, hash, id, etc.)

13. Desenvolvido por

Matheus Vargas — Certificates API (MVP)