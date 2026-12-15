from sqlalchemy import Boolean, CheckConstraint, ForeignKey, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.connection import Base


class Componente(Base):
    __tablename__ = "componentes"
    __table_args__ = (
        CheckConstraint("intervalo_km IS NULL OR intervalo_km > 0", name="ck_componente_intervalo_km_positivo"),
        CheckConstraint("intervalo_meses IS NULL OR intervalo_meses > 0", name="ck_componente_intervalo_meses_positivo"),
        CheckConstraint("alerta_km >= 0", name="ck_componente_alerta_km_nao_negativo"),
        CheckConstraint("alerta_dias >= 0", name="ck_componente_alerta_dias_nao_negativo"),
    )

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    veiculo_id: Mapped[int] = mapped_column(ForeignKey("veiculos.id", ondelete="CASCADE"), nullable=False, index=True)
    nome: Mapped[str] = mapped_column(String(100), nullable=False)
    categoria: Mapped[str] = mapped_column(String(100), nullable=False)
    intervalo_km: Mapped[int | None] = mapped_column(Integer)
    intervalo_meses: Mapped[int | None] = mapped_column(Integer)
    alerta_km: Mapped[int] = mapped_column(Integer, default=1000, nullable=False)
    alerta_dias: Mapped[int] = mapped_column(Integer, default=30, nullable=False)
    observacoes: Mapped[str | None] = mapped_column(Text)
    ativo: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)

    veiculo: Mapped["Veiculo"] = relationship(back_populates="componentes")
    manutencoes: Mapped[list["Manutencao"]] = relationship(back_populates="componente")
