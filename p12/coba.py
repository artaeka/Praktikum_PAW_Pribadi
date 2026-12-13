from sqlalchemy import select

from app.database import get_db
from app.models import Matkul

db = next(get_db())

hasil = db.scalars(
    select(Matkul).where(Matkul.sks == 3).order_by(Matkul.nama)
).all()

for m in hasil:
    print(m.kode, m.nama, m.sks)

db.close()