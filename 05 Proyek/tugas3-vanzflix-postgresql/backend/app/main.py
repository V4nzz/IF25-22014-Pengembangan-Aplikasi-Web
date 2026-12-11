from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from sqlalchemy import select
from sqlalchemy.orm import Session, joinedload

from app.database import get_db
from app.models import Item, Kategori

app = FastAPI(title="VANZFLIX API - Tugas 3 PostgreSQL")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

DB = Annotated[Session, Depends(get_db)]


class KategoriOut(BaseModel):
    id: int
    nama: str


class ItemIn(BaseModel):
    judul: str = Field(..., min_length=2, max_length=200)
    kategori: str = Field(..., min_length=2, max_length=50)
    sutradara: str | None = None
    tahunRilis: int | None = Field(default=None, ge=1888, le=2100)
    rating: float | None = Field(default=None, ge=0.0, le=10.0)


class ItemOut(BaseModel):
    id: int
    judul: str
    kategori_id: int
    kategori: str
    sutradara: str | None = None
    tahunRilis: int | None = None
    rating: float | None = None


def _serialize_item(item: Item) -> ItemOut:
    return ItemOut(
        id=item.id,
        judul=item.judul,
        kategori_id=item.kategori_id,
        kategori=item.kategori_rel.nama,
        sutradara=item.sutradara,
        tahunRilis=item.tahun_rilis,
        rating=float(item.rating) if item.rating is not None else None,
    )


def _get_or_create_kategori(db: Session, nama: str) -> Kategori:
    kat = db.scalar(select(Kategori).where(Kategori.nama == nama))
    if not kat:
        kat = Kategori(nama=nama)
        db.add(kat)
        db.flush()
    return kat


@app.get("/")
def beranda():
    return {"pesan": "API VANZFLIX berjalan dengan PostgreSQL"}


@app.get("/kategori", response_model=list[KategoriOut])
def list_kategori(db: DB):
    kats = db.scalars(select(Kategori).order_by(Kategori.id)).all()
    return [KategoriOut(id=k.id, nama=k.nama) for k in kats]


@app.get("/items", response_model=list[ItemOut])
def list_items(db: DB):
    stmt = select(Item).options(joinedload(Item.kategori_rel)).order_by(Item.id)
    items = db.scalars(stmt).all()
    return [_serialize_item(item) for item in items]


@app.get("/items/{item_id}", response_model=ItemOut)
def get_item(item_id: int, db: DB):
    stmt = select(Item).options(joinedload(Item.kategori_rel)).where(Item.id == item_id)
    item = db.scalar(stmt)
    if not item:
        raise HTTPException(status_code=404, detail="Item tidak ditemukan")
    return _serialize_item(item)


@app.post("/items", response_model=ItemOut, status_code=status.HTTP_201_CREATED)
def create_item(payload: ItemIn, db: DB):
    kat = _get_or_create_kategori(db, payload.kategori.strip())
    baru = Item(
        judul=payload.judul.strip(),
        kategori_id=kat.id,
        sutradara=payload.sutradara,
        tahun_rilis=payload.tahunRilis,
        rating=payload.rating,
    )
    db.add(baru)
    db.commit()
    db.refresh(baru)
    baru.kategori_rel = kat
    return _serialize_item(baru)


@app.put("/items/{item_id}", response_model=ItemOut)
def update_item(item_id: int, payload: ItemIn, db: DB):
    stmt = select(Item).options(joinedload(Item.kategori_rel)).where(Item.id == item_id)
    item = db.scalar(stmt)
    if not item:
        raise HTTPException(status_code=404, detail="Item tidak ditemukan")

    kat = _get_or_create_kategori(db, payload.kategori.strip())
    item.judul = payload.judul.strip()
    item.kategori_id = kat.id
    item.sutradara = payload.sutradara
    item.tahun_rilis = payload.tahunRilis
    item.rating = payload.rating
    db.commit()
    db.refresh(item)
    item.kategori_rel = kat
    return _serialize_item(item)


@app.delete("/items/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_item(item_id: int, db: DB):
    item = db.scalar(select(Item).where(Item.id == item_id))
    if not item:
        raise HTTPException(status_code=404, detail="Item tidak ditemukan")
    db.delete(item)
    db.commit()
    return

