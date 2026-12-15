from datetime import datetime
from sqlalchemy import DateTime, ForeignKey, Integer, String, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.connection import Base


class Veiculo(Base):
    __tablename__ = "veiculos"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    usuario_id: Mapped[int] = mapped_column(ForeignKey("usuarios.id", ondelete="CASCADE"), nullable=False, index=True)
    marca: Mapped[str] = mapped_column(String(100), nullable=False)
    modelo: Mapped[str] = mapped_column(String(100), nullable=False)
    ano_fabricacao: Mapped[int | None] = mapped_column(Integer)
    ano_modelo: Mapped[int | None] = mapped_column(Integer)
    versao: Mapped[str | None] = mapped_column(String(100))
    motorizacao: Mapped[str | None] = mapped_column(String(50))
    placa: Mapped[str | None] = mapped_column(String(10), unique=True, index=True)
    quilometragem_atual: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    criado_em: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    usuario: Mapped["Usuario"] = relationship(back_populates="veiculos")
    componentes: Mapped[list["Componente"]] = relationship(
        back_populates="veiculo", cascade="all, delete-orphan"
    )
    despesas: Mapped[list["Despesa"]] = relationship(
        back_populates="veiculo", cascade="all, delete-orphan"
    )
    historico_quilometragem: Mapped[list["HistoricoQuilometragem"]] = relationship(
        back_populates="veiculo", cascade="all, delete-orphan"
    )
