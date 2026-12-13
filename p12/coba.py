from sqlalchemy import select

from app.database import get_db
from app.models import Matkul

db = next(get_db())

# Tambah satu mata kuliah baru, hanya bila kodenya belum ada
kode_baru = "IF25-21040"
ada = db.scalar(select(Matkul).where(Matkul.kode == kode_baru))
if ada is None:
    db.add(Matkul(kode=kode_baru, nama="Rekayasa Perangkat Lunak", sks=3))
    # db.commit()   <- sengaja dihapus
    print("Ditambahkan:", kode_baru)
else:
    print("Sudah ada di basis data:", kode_baru)

# Mata kuliah ber-SKS 3 urut nama
hasil = db.scalars(
    select(Matkul).where(Matkul.sks == 3).order_by(Matkul.nama)
).all()

for m in hasil:
    print(m.kode, m.nama, m.sks)

db.close()