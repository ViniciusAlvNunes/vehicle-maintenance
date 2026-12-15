# VULCAN — Gestão de Manutenção Veicular

Sistema web para acompanhar manutenção, quilometragem, vida útil dos componentes e despesas dos veículos.

## Tecnologias iniciais

- Python + FastAPI
- SQLAlchemy
- SQLite
- HTML, CSS e JavaScript
- Pytest

## Requisitos

- Python 3.11 ou superior
- Git

## Executar o backend no Windows (PowerShell)

```powershell
cd backend
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
Copy-Item .env.example .env
uvicorn app.main:app --reload
```

No navegador:

- API: http://127.0.0.1:8000
- Documentação interativa: http://127.0.0.1:8000/docs
- Verificação: http://127.0.0.1:8000/api/health

## Executar testes

Dentro da pasta `backend`, com o ambiente virtual ativado:

```powershell
$env:PYTHONPATH = "."
pytest
```

## Frontend

Abra `frontend/index.html` no navegador. Nesta primeira etapa ele é apenas uma página de apresentação; a integração com a API será construída depois.

## Estrutura

- `backend/`: API e regras do sistema.
- `frontend/`: interface web.
- `docs/`: documentação técnica.
