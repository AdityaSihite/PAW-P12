from app.database import SessionLocal
from app.models import Matkul

db = SessionLocal()

try:
    # 1. Cetak mata kuliah ber-SKS 3 urut nama
    print("=== Daftar Mata Kuliah 3 SKS (Urut Nama) ===")
    daftar_3_sks = (
        db.query(Matkul)
        .filter(Matkul.sks == 3)
        .order_by(Matkul.nama.asc())
        .all()
    )
    for mk in daftar_3_sks:
        print(f"- [{mk.id}] {mk.kode}: {mk.nama} ({mk.sks} SKS)")

    # 2. Tambah satu mata kuliah dengan db.commit()
    mk_baru = Matkul(kode="IF25-22031", nama="Kecerdasan Buatan", sks=3)
    #db.add(mk_baru)
    db.commit()
    print("\nBerhasil menyimpan IF25-22030 dengan db.commit().")
finally:
    db.close()