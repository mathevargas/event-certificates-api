from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.openapi.utils import get_openapi
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
import logging
import time

from app.controllers.certificado_controller import router as certificado_router
from app.database import init_db

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s"
)
log = logging.getLogger("certificates-api")

app = FastAPI(
    title="Certificates API",
    version="1.0.0",
    description="Microserviço responsável pela geração e validação de certificados."
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[],  # deixa vazio e usa regex abaixo
    allow_origin_regex=r"^https?://(localhost|127\.0\.0\.1)(:\d+)?$",
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
    expose_headers=["Content-Disposition", "X-Certificado-Codigo"],
)

@app.on_event("startup")
def on_startup():
    log.info("Startup: init_db()")
    init_db()

@app.middleware("http")
async def log_requests(request: Request, call_next):
    start = time.time()

    metodo = request.method
    uri = request.url.path
    ip = request.client.host if request.client else None
    print(f"📌 LOG API → {metodo} {uri} | IP: {ip}")

    body_bytes = b""
    try:
        body_bytes = await request.body()
    except Exception:
        body_bytes = b""

    body_preview = ""
    if body_bytes:
        try:
            body_preview = body_bytes.decode("utf-8", errors="ignore")
            if len(body_preview) > 2000:
                body_preview = body_preview[:2000] + "...(truncado)"
        except Exception:
            body_preview = "<nao-decodificavel>"

    log.info(
        "REQ %s %s | ip=%s | origin=%s | auth=%s | ct=%s | body=%s",
        request.method,
        request.url.path,
        request.client.host if request.client else None,
        request.headers.get("origin"),
        "sim" if request.headers.get("authorization") else "nao",
        request.headers.get("content-type"),
        body_preview if body_preview else "-"
    )

    try:
        response = await call_next(request)
    except Exception as e:
        log.exception("ERRO no processamento: %s %s -> %s", request.method, request.url.path, str(e))
        raise

    ms = int((time.time() - start) * 1000)

    cd = response.headers.get("content-disposition") or response.headers.get("Content-Disposition")
    log.info(
        "RES %s %s | status=%s | %sms | cd=%s",
        request.method,
        request.url.path,
        response.status_code,
        ms,
        cd if cd else "-"
    )

    print(f"✅ RES API → {metodo} {uri} | status: {response.status_code} | {ms}ms")

    return response

@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    body = await request.body()
    try:
        body_text = body.decode("utf-8", errors="ignore")
    except Exception:
        body_text = "<nao-decodificavel>"

    log.warning(
        "422 VALIDATION %s %s | errors=%s | body=%s",
        request.method,
        request.url.path,
        exc.errors(),
        body_text
    )

    return JSONResponse(
        status_code=422,
        content={"detail": exc.errors(), "body": body_text}
    )

app.include_router(certificado_router)

def custom_openapi():
    if app.openapi_schema:
        return app.openapi_schema

    openapi_schema = get_openapi(
        title="Certificates API",
        version="1.0.0",
        description="Microserviço responsável pela geração e validação de certificados.",
        routes=app.routes,
    )

    openapi_schema["components"]["securitySchemes"] = {
        "BearerAuth": {"type": "http", "scheme": "bearer", "bearerFormat": "JWT"}
    }

    app.openapi_schema = openapi_schema
    return app.openapi_schema

app.openapi = custom_openapi

@app.get("/")
def root():
    return {"message": "Certificates API is running!"}
