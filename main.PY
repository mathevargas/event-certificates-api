from fastapi import FastAPI
from app.controllers.certificado_controller import router as certificado_router

app = FastAPI(
    title="Certificates API",
    version="1.0.0",
    description="Microserviço responsável pela geração de certificados.",
)

app.include_router(certificado_router)

@app.get("/")
def root():
    return {"message": "Certificates API is running!"}
