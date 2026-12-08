from sqlalchemy import CheckConstraint, Column, Integer, String, Text
from app.database import Base


class Matkul(Base):
    __tablename__ = "matkul"

    id = Column(Integer, primary_key=True, index=True)
    kode = Column(String(12), unique=True, nullable=False, index=True)
    nama = Column(Text, nullable=False)
    sks = Column(Integer, nullable=False)
    deskripsi = Column(Text, nullable=True)

    __table_args__ = (
        CheckConstraint("sks BETWEEN 1 AND 6", name="matkul_sks_check"),
    )