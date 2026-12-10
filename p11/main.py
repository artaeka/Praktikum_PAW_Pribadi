from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="API KRS")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
    allow_headers=["*"],
)

DATA: list[dict] = [
    {"kode": "IF25-22014", "nama": "Pengembangan Aplikasi Web", "sks": 3},
    {"kode": "IF25-22017", "nama": "Pengembangan Aplikasi Mobile", "sks": 3},
    {"kode": "IF25-21012", "nama": "Basis Data", "sks": 3},
    {"kode": "IF25-21099", "nama": "Kerja Praktik", "sks": 2},
]

class MatkulIn(BaseModel):
    kode: str = Field(pattern=r"^IF\d{2}-\d{5}$")
    nama: str = Field(min_length=3)
    sks: int = Field(ge=1, le=6)


class MatkulOut(BaseModel):
    kode: str
    nama: str
    sks: int

class MatkulUbah(BaseModel):
    nama: str = Field(min_length=3)
    sks: int = Field(ge=1, le=6)

@app.get("/")
def beranda():
    return {"pesan": "API KRS berjalan"}

@app.get("/halo/{nama}")
def halo(nama: str):
    return {"pesan": f"Halo, {nama}! Selamat datang di API KRS"}

# TODO 1: GET /matkul dengan query sks (opsional) dan batas (bawaan 5 + A)
@app.get("/matkul", response_model=list[MatkulOut])
def daftar(sks: int | None = None, batas: int = 14):
    hasil = [m for m in DATA if sks is None or m["sks"] == sks]
    return hasil[:batas]

# TODO 2: GET /matkul/{kode}, 404 bila tidak ada
@app.get("/matkul/{kode}", response_model=MatkulOut)
def detail(kode: str):
    for m in DATA:
        if m["kode"] == kode:
            return m
    raise HTTPException(status_code=404, detail=f"Mata kuliah {kode} tidak ditemukan")

# TODO 3: model MatkulIn dan POST /matkul (201, 409 bila kode sudah ada)
@app.post("/matkul", response_model=MatkulOut, status_code=201)
def tambah(data: MatkulIn):
    for m in DATA:
        if m["kode"] == data.kode:
            raise HTTPException(status_code=409, detail=f"Kode {data.kode} sudah ada")
    baru = data.model_dump()
    DATA.append(baru)
    return baru

# TODO 4: PUT /matkul/{kode} dan DELETE /matkul/{kode} (204)
@app.put("/matkul/{kode}", response_model=MatkulOut)
def ubah(kode: str, data: MatkulUbah):
    for m in DATA:
        if m["kode"] == kode:
            m["nama"] = data.nama
            m["sks"] = data.sks
            return m
    raise HTTPException(status_code=404, detail=f"Mata kuliah {kode} tidak ditemukan")

@app.delete("/matkul/{kode}", status_code=204)
def hapus(kode: str):
    for m in DATA:
        if m["kode"] == kode:
            DATA.remove(m)
            return
    raise HTTPException(status_code=404, detail=f"Mata kuliah {kode} tidak ditemukan")
# TODO tingkat 3: CORSMiddleware untuk http://localhost:3000
