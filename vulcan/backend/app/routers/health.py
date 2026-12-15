from fastapi import APIRouter

router = APIRouter(tags=["Health"])


@router.get("/health")
def health_check():
    """Verifica se a API está disponível."""
    return {"status": "ok", "service": "vulcan-api"}
