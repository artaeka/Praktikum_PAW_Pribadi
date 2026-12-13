from sqlalchemy import (Column, Integer, String, ForeignKey,
                        CheckConstraint, DateTime, func)
from sqlalchemy.orm import relationship
from database import Base

class Kategori(Base):
    __tablename__ = "kategori"
    id = Column(Integer, primary_key=True)
    nama = Column(String(100), nullable=False, unique=True)
    proyek = relationship("Proyek", back_populates="kategori")

class Proyek(Base):
    __tablename__ = "proyek"
    __table_args__ = (
        CheckConstraint("tahun IS NULL OR tahun BETWEEN 2000 AND 2100",
                        name="ck_proyek_tahun"),
    )
    id = Column(Integer, primary_key=True)
    judul = Column(String(150), nullable=False)
    teknologi = Column(String(200))
    tahun = Column(Integer)
    tautan = Column(String(500))
    kategori_id = Column(Integer, ForeignKey("kategori.id", ondelete="RESTRICT"),
                         nullable=False)
    dibuat_pada = Column(DateTime, server_default=func.now())
    kategori = relationship("Kategori", back_populates="proyek")