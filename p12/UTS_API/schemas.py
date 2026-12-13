from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field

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