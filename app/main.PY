from fastapi import FastAPI
from app.controllers.certificado_controller import router as certificado_router
from app.database import init_db

app = FastAPI(
    title="Certificates API",
    version="1.0.0",
    description="Microserviço responsável pela geração e validação de certificados."
)

# cria tabelas no banco
init_db()

# rotas protegidas + rota pública (validar)
app.include_router(certificado_router)


@app.get("/")
def root():
    return {"message": "Certificates API is running!"}
