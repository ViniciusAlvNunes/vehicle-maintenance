# Importar os modelos aqui permite ao Alembic localizar todas as tabelas.
from app.models.usuario import Usuario
from app.models.veiculo import Veiculo
from app.models.componente import Componente
from app.models.manutencao import Manutencao
from app.models.despesa import Despesa
from app.models.historico_quilometragem import HistoricoQuilometragem

__all__ = [
    "Usuario",
    "Veiculo",
    "Componente",
    "Manutencao",
    "Despesa",
    "HistoricoQuilometragem",
]
