from fastapi import FastAPI

from app.routers.health import router as health_router

app = FastAPI(
    title="VULCAN API",
    description="API de gestão de manutenção veicular.",
    version="0.1.0",
)

app.include_router(health_router, prefix="/api")


@app.get("/", tags=[" raiz"])
def read_root():
    """Endpoint inicial para confirmar que a API está respondendo."""
    return {
        "project": "VULCAN",
        "message": "API de gestão de manutenção veicular",
        "docs": "/docs",
    }
