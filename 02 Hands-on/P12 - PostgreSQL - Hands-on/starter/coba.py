from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import engine
from app.models import Matkul


def main():
    with Session(engine) as db:
        # 1. Cetak mata kuliah ber-SKS 3 urut nama
        stmt = select(Matkul).where(Matkul.sks == 3).order_by(Matkul.nama)
        hasil = db.scalars(stmt).all()
        print("Mata kuliah ber-SKS 3 (urut nama):")
        for mk in hasil:
            print(f"- {mk.kode} | {mk.nama} ({mk.sks} SKS)")

        # 2. Tambah satu mata kuliah baru secara permanen dengan db.commit()
        existing = db.scalar(select(Matkul).where(Matkul.kode == "IF25-22099"))
        if not existing:
            baru = Matkul(
                kode="IF25-22099",
                nama="Pemrograman Lanjut",
                sks=3,
                deskripsi="Mata kuliah pilihan pemrograman",
            )
            db.add(baru)
            db.commit()
            print("Berhasil menambah matkul IF25-22099 ke PostgreSQL.")
        else:
            print("Matkul IF25-22099 sudah tersimpan di PostgreSQL.")


if __name__ == "__main__":
    main()
