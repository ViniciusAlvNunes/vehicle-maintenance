from datetime import date, datetime

from sqlalchemy import Date, DateTime, ForeignKey, Integer, String, Text, func, CheckConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.connection import Base


class Manutencao(Base):
    __tablename__ = "manutencoes"
    __table_args__ = (
        CheckConstraint("quilometragem >= 0", name="ck_manutencao_km_nao_negativo"),
    )

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    componente_id: Mapped[int] = mapped_column(ForeignKey("componentes.id", ondelete="RESTRICT"), nullable=False, index=True)
    data_manutencao: Mapped[date] = mapped_column(Date, nullable=False)
    quilometragem: Mapped[int] = mapped_column(Integer, nullable=False)
    descricao: Mapped[str | None] = mapped_column(Text)
    local: Mapped[str | None] = mapped_column(String(150))
    observacoes: Mapped[str | None] = mapped_column(Text)
    criado_em: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    componente: Mapped["Componente"] = relationship(back_populates="manutencoes")
    despesas: Mapped[list["Despesa"]] = relationship(back_populates="manutencao")
