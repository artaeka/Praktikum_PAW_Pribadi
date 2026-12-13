import json
from pathlib import Path
from database import SessionLocal
from models import Kategori, Proyek

data = json.loads((Path(__file__).parent / "koleksi.json").read_text(encoding="utf-8"))
db = SessionLocal()
try:
    kategori = {k.nama: k for k in db.query(Kategori)}
    for d in data:
        if d["kategori"] not in kategori:
            kategori[d["kategori"]] = Kategori(nama=d["kategori"])
            db.add(kategori[d["kategori"]])
            db.flush()
        if db.query(Proyek).filter_by(judul=d["judul"]).first():
            continue
        db.add(Proyek(
            judul=d["judul"],
            teknologi=d.get("teknologi") or None,
            tahun=d.get("tahun") or None,
            tautan=d.get("tautan") or None,
            kategori_id=kategori[d["kategori"]].id,
        ))
    db.commit()
finally:
    db.close()