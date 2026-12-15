from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field, field_validator

class KategoriIn(BaseModel):
    nama: str = Field(min_length=1, max_length=100)

class KategoriOut(KategoriIn):
    model_config = ConfigDict(from_attributes=True)
    id: int

class ProyekIn(BaseModel):
    judul: str = Field(min_length=1, max_length=150)
    teknologi: str | None = Field(default=None, max_length=200)
    tahun: int | None = Field(default=None, ge=2000, le=2100)
    tautan: str | None = Field(default=None, max_length=500)
    kategori_id: int

class ProyekOut(ProyekIn):
    model_config = ConfigDict(from_attributes=True)
    id: int
    dibuat_pada: datetime | None = None

class DeskripsiIn(BaseModel):
    teks: str = Field(min_length=20, max_length=3000)

class SaranAI(BaseModel):          # bentuk jawaban mentah dari AI
    judul: str = Field(min_length=1, max_length=150)
    teknologi: str | None = Field(default=None, max_length=200)
    tahun: int | None = Field(default=None, ge=2000, le=2100)
    kategori: str = Field(min_length=1, max_length=100)
    ringkasan: str = Field(min_length=1, max_length=300)

    @field_validator("teknologi", mode="before")
    @classmethod
    def kosong_jadi_none(cls, v):
        return None if isinstance(v, str) and not v.strip() else v

class SaranOut(BaseModel):         # yang dikembalikan API ke pengguna
    judul: str
    teknologi: str | None = None
    tahun: int | None = None
    kategori_id: int
    kategori: str
    ringkasan: str