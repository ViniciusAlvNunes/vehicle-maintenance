from datetime import datetime

from sqlalchemy import CheckConstraint, DateTime, ForeignKey, Integer, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.connection import Base


class HistoricoQuilometragem(Base):
    __tablename__ = "historico_quilometragem"
    __table_args__ = (
        CheckConstraint("quilometragem >= 0", name="ck_historico_km_nao_negativo"),
    )

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    veiculo_id: Mapped[int] = mapped_column(ForeignKey("veiculos.id", ondelete="CASCADE"), nullable=False, index=True)
    quilometragem: Mapped[int] = mapped_column(Integer, nullable=False)
    data_registro: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    veiculo: Mapped["Veiculo"] = relationship(back_populates="historico_quilometragem")
