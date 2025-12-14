CERTIFICATES API — Serviço de Emissão e Validação de Certificados (PDF + Templates) — Python + FastAPI

Este microserviço é responsável por emitir certificados em PDF e permitir a validação pública por código.
Ele faz parte da arquitetura de microserviços do Sistema de Eventos e é consumido diretamente pelo Portal Web.

1) Objetivo

Fornecer um serviço centralizado para certificados:

Gerar certificado em PDF (HTML → PDF)

Salvar o registro do certificado no banco (para validação posterior)

Gerar código único de autenticação

Validar publicamente um certificado via código (sem login)

Manter estrutura modular:

Controller → DTO → Service → Template → PDF → Database

2) Tecnologias Utilizadas

Python 3.10+

FastAPI — API REST

Uvicorn — servidor ASGI

Pydantic — validação do payload (DTO)

Jinja2 — renderização do template HTML do certificado

WeasyPrint — conversão HTML → PDF

PostgreSQL (recomendado) ou outro suporte do projeto — persistência dos certificados

CORS Middleware — liberação de acesso via browser

JWT (Bearer) — proteção dos endpoints de emissão (via dependency)

3) Estrutura do Projeto
certificates-api-python/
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
│   ├── security/
│   │     └── deps.py                (auth_required / JWT validation)
│   ├── templates/
│   │     └── certificado_template.html
│   ├── utils/
│   │     └── template_utils.py      (render Jinja2)
│   └── database.py                  (init_db / conexão / tabelas)
│
└── app/main.py (ou main.py, conforme seu entrypoint)

4) Sessão e Segurança (JWT)

O endpoint de emissão (/gerar e /gerar-pdf) é protegido por JWT

O portal envia:

Authorization: Bearer <token>

A validação do certificado (/validar/{codigo}) é pública (sem token)

5) Como a emissão funciona (fluxo completo)

Portal chama POST /certificados/gerar-pdf

API valida JWT (auth_required)

Service:

monta dados do certificado (nome/evento/data)

gera codigo único (hash/uuid)

renderiza o HTML via Jinja2 (certificado_template.html)

converte para PDF com WeasyPrint

salva no banco (registro + código)

API responde com:

application/pdf

header Content-Disposition: attachment; filename="certificado_<codigo>.pdf"

O portal baixa o PDF e pode redirecionar para tela de resultado/validação usando o código.

6) Endpoints
6.1 Gerar certificado (legado / JSON)

POST /certificados/gerar (protegido)

Body (exemplo):

{
  "nome": "João Silva",
  "evento": "Semana Acadêmica"
}


Resposta (exemplo):

{
  "status": "ok",
  "codigo": "abc123...",
  "nome": "João Silva",
  "evento": "Semana Acadêmica"
}


Esse endpoint é útil para debug, mas o portal usa o gerar-pdf.

6.2 Gerar certificado em PDF (principal)

POST /certificados/gerar-pdf (protegido)

Body (modelo compatível com o portal):

{
  "idEvento": 1,
  "email": "usuario@email.com",
  "nome": "João Silva",
  "evento": "Workshop de Microsserviços"
}


Resposta:

200 OK

Content-Type: application/pdf

Content-Disposition: attachment; filename="certificado_<CODIGO>.pdf"

O portal extrai o código do header Content-Disposition.

6.3 Validar certificado (público)

GET /certificados/validar/{codigo} (público)

Resposta (exemplo):

{
  "status": "valido",
  "nome": "João Silva",
  "evento": "Workshop de Microsserviços",
  "data_emissao": "2025-12-13"
}

7) CORS e Headers importantes (portal no browser)

Como a emissão é via navegador, o CORS precisa permitir o portal:

allow_origin_regex para liberar http://localhost:* e http://127.0.0.1:*

expose_headers para permitir o JS ler:

Content-Disposition

X-Certificado-Codigo (se você usar esse header futuramente)

Isso é obrigatório para o portal conseguir obter o nome do arquivo/código no download.

8) Banco de Dados (Certificados)

A Certificates API mantém um banco próprio (ex.: certificatesdb) para persistir certificados emitidos.

Campos típicos (exemplo lógico):

id

codigo (único)

nome_participante

evento

data_emissao

(opcional) email, id_evento

A tabela exata depende do seu database.py / model.

9) Como executar localmente

Instalar dependências:

pip install fastapi uvicorn jinja2 weasyprint


Subir:

uvicorn app.main:app --reload --port 8001


Swagger:

http://localhost:8001/docs

10) Observações importantes (PDF)

O template certificado_template.html é a “fonte” visual do certificado.

Para evitar falhas com imagens externas (ex.: Wikimedia 404), o ideal é:

usar imagem local (assets do projeto) ou

usar um link estável ou

remover a imagem do template

11) Status do Microserviço

Emissão PDF real (WeasyPrint): ✅ OK

Template HTML (Jinja2): ✅ OK

Download via StreamingResponse: ✅ OK

Validação pública por código: ✅ OK

JWT para emissão: ✅ OK

CORS + expose headers para browser: ✅ OK

12) Desenvolvido por

Matheus Vargas — Certificates API (FastAPI + WeasyPrint + Templates + Validação pública)