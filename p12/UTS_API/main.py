from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from database import SessionLocal
from models import Proyek, Kategori
from schemas import (ProyekIn, ProyekOut, KategoriIn, KategoriOut,
                     DeskripsiIn, SaranOut)
import ai

app = FastAPI(title="API Portofolio Proyek")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# ---------- Kategori ----------
@app.get("/kategori", response_model=list[KategoriOut])
def list_kategori(db: Session = Depends(get_db)):
    return db.query(Kategori).order_by(Kategori.nama).all()

@app.post("/kategori", response_model=KategoriOut, status_code=201)
def tambah_kategori(data: KategoriIn, db: Session = Depends(get_db)):
    k = Kategori(**data.model_dump())
    db.add(k)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(409, "Nama kategori sudah ada")
    db.refresh(k)
    return k

# ---------- Proyek ----------
def cek_kategori(db: Session, kategori_id: int):
    if not db.get(Kategori, kategori_id):
        raise HTTPException(404, "Kategori tidak ditemukan")

@app.get("/proyek", response_model=list[ProyekOut])
def list_proyek(db: Session = Depends(get_db)):
    return db.query(Proyek).order_by(Proyek.id).all()

@app.get("/proyek/{proyek_id}", response_model=ProyekOut)
def detail_proyek(proyek_id: int, db: Session = Depends(get_db)):
    p = db.get(Proyek, proyek_id)
    if not p:
        raise HTTPException(404, "Proyek tidak ditemukan")
    return p

@app.post("/proyek", response_model=ProyekOut, status_code=201)
def tambah_proyek(data: ProyekIn, db: Session = Depends(get_db)):
    cek_kategori(db, data.kategori_id)
    p = Proyek(**data.model_dump())
    db.add(p); db.commit(); db.refresh(p)
    return p

@app.post("/proyek/saran-ai", response_model=SaranOut)
def saran_proyek(data: DeskripsiIn, db: Session = Depends(get_db)):
    semua = db.query(Kategori).order_by(Kategori.nama).all()
    if not semua:
        raise HTTPException(409, "Belum ada kategori. Tambahkan kategori dulu.")
    return ai.buat_saran(data.teks, semua)

@app.put("/proyek/{proyek_id}", response_model=ProyekOut)
def ubah_proyek(proyek_id: int, data: ProyekIn, db: Session = Depends(get_db)):
    p = db.get(Proyek, proyek_id)
    if not p:
        raise HTTPException(404, "Proyek tidak ditemukan")
    cek_kategori(db, data.kategori_id)
    for k, v in data.model_dump().items():
        setattr(p, k, v)
    db.commit(); db.refresh(p)
    return p

@app.delete("/proyek/{proyek_id}")
def hapus_proyek(proyek_id: int, db: Session = Depends(get_db)):
    p = db.get(Proyek, proyek_id)
    if not p:
        raise HTTPException(404, "Proyek tidak ditemukan")
    db.delete(p); db.commit()
    return {"pesan": "Proyek berhasil dihapus"}