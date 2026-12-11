from sqlalchemy import CheckConstraint, ForeignKey, Integer, Numeric, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


class Kategori(Base):
    __tablename__ = "kategori"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    nama: Mapped[str] = mapped_column(String(50), unique=True, nullable=False)

    items: Mapped[list["Item"]] = relationship("Item", back_populates="kategori_rel")


class Item(Base):
    __tablename__ = "item"
    __table_args__ = (
        CheckConstraint("char_length(trim(judul)) >= 2", name="ck_item_judul_min_len"),
        CheckConstraint("tahun_rilis BETWEEN 1888 AND 2100", name="ck_item_tahun_range"),
        CheckConstraint("rating BETWEEN 0.0 AND 10.0", name="ck_item_rating_range"),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    judul: Mapped[str] = mapped_column(Text, nullable=False)
    kategori_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("kategori.id", ondelete="RESTRICT"), nullable=False
    )
    sutradara: Mapped[str | None] = mapped_column(Text, nullable=True)
    tahun_rilis: Mapped[int | None] = mapped_column(Integer, nullable=True)
    rating: Mapped[float | None] = mapped_column(Numeric(3, 1), nullable=True)

    kategori_rel: Mapped[Kategori] = relationship("Kategori", back_populates="items")

