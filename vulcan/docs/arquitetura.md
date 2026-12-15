# Arquitetura inicial

O VULCAN começa como um monólito modular:

- `backend/app/routers`: endpoints HTTP.
- `backend/app/services`: regras de negócio.
- `backend/app/models`: modelos SQLAlchemy.
- `backend/app/schemas`: validação e formatos de entrada/saída.
- `backend/app/database`: conexão e sessões do banco.
- `frontend`: HTML, CSS e JavaScript independentes.

O frontend consumirá a API REST do FastAPI. O banco inicial será SQLite, com configuração preparada para PostgreSQL por meio de `DATABASE_URL`.
