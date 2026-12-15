from datetime import date, datetime

from sqlalchemy import CheckConstraint, Date, DateTime, ForeignKey, Integer, String, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.connection import Base


class Despesa(Base):
    __tablename__ = "despesas"
    __table_args__ = (
        CheckConstraint("valor_centavos >= 0", name="ck_despesa_valor_nao_negativo"),
    )

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    veiculo_id: Mapped[int] = mapped_column(ForeignKey("veiculos.id", ondelete="CASCADE"), nullable=False, index=True)
    manutencao_id: Mapped[int | None] = mapped_column(ForeignKey("manutencoes.id", ondelete="SET NULL"), index=True)
    categoria: Mapped[str] = mapped_column(String(100), nullable=False)
    descricao: Mapped[str] = mapped_column(String(255), nullable=False)
    valor_centavos: Mapped[int] = mapped_column(Integer, nullable=False)
    data_despesa: Mapped[date] = mapped_column(Date, nullable=False)
    criado_em: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    veiculo: Mapped["Veiculo"] = relationship(back_populates="despesas")
    manutencao: Mapped["Manutencao | None"] = relationship(back_populates="despesas")
