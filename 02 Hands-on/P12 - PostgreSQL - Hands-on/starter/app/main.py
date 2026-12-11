from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException, Query, status
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Matkul

app = FastAPI(title="API KRS dengan PostgreSQL")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
    allow_headers=["*"],
)

DB = Annotated[Session, Depends(get_db)]

# Digit terakhir NIM 123140094 adalah 4 -> A = 4, batas bawaan = 5 + 4 = 9
BATAS_BAWAAN = 9


class MatkulIn(BaseModel):
    kode: str = Field(..., min_length=2, max_length=12)
    nama: str = Field(..., min_length=3, max_length=100)
    sks: int = Field(..., ge=1, le=6)
    deskripsi: str | None = None


class MatkulOut(MatkulIn):
    id: int
    model_config = ConfigDict(from_attributes=True)


@app.get("/")
def beranda():
    return {"pesan": "API KRS dengan PostgreSQL berjalan"}


@app.get("/matkul", response_model=list[MatkulOut])
def get_matkul(
    db: DB,
    sks: int | None = None,
    batas: int = Query(default=BATAS_BAWAAN, ge=1),
):
    stmt = select(Matkul)
    if sks is not None:
        stmt = stmt.where(Matkul.sks == sks)
    stmt = stmt.order_by(Matkul.id).limit(batas)
    return db.scalars(stmt).all()


@app.get("/matkul/{kode}", response_model=MatkulOut)
def get_matkul_by_kode(kode: str, db: DB):
    mk = db.scalar(select(Matkul).where(Matkul.kode == kode))
    if not mk:
        raise HTTPException(status_code=404, detail="Mata kuliah tidak ditemukan")
    return mk


@app.post("/matkul", response_model=MatkulOut, status_code=status.HTTP_201_CREATED)
def create_matkul(payload: MatkulIn, db: DB):
    existing = db.scalar(select(Matkul).where(Matkul.kode == payload.kode))
    if existing:
        raise HTTPException(status_code=409, detail="Kode mata kuliah sudah ada")

    baru = Matkul(**payload.model_dump())
    db.add(baru)
    db.commit()
    db.refresh(baru)
    return baru


@app.put("/matkul/{kode}", response_model=MatkulOut)
def update_matkul(kode: str, payload: MatkulIn, db: DB):
    mk = db.scalar(select(Matkul).where(Matkul.kode == kode))
    if not mk:
        raise HTTPException(status_code=404, detail="Mata kuliah tidak ditemukan")

    if payload.kode != kode:
        dup = db.scalar(select(Matkul).where(Matkul.kode == payload.kode))
        if dup:
            raise HTTPException(status_code=409, detail="Kode mata kuliah sudah ada")

    mk.kode = payload.kode
    mk.nama = payload.nama
    mk.sks = payload.sks
    mk.deskripsi = payload.deskripsi
    db.commit()
    db.refresh(mk)
    return mk


@app.delete("/matkul/{kode}", status_code=status.HTTP_204_NO_CONTENT)
def delete_matkul(kode: str, db: DB):
    mk = db.scalar(select(Matkul).where(Matkul.kode == kode))
    if not mk:
        raise HTTPException(status_code=404, detail="Mata kuliah tidak ditemukan")

    db.delete(mk)
    db.commit()
    return
