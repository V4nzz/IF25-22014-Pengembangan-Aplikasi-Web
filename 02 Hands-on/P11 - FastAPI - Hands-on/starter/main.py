from fastapi import FastAPI, HTTPException, Query, status
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

app = FastAPI(title="API KRS")

# CORSMiddleware untuk http://localhost:3000
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Digit terakhir NIM 123140094 adalah 4 -> A = 4, batas bawaan = 5 + 4 = 9
BATAS_BAWAAN = 9

DATA: list[dict] = [
    {"kode": "IF25-22014", "nama": "Pengembangan Aplikasi Web", "sks": 3},
    {"kode": "IF25-22017", "nama": "Pengembangan Aplikasi Mobile", "sks": 3},
    {"kode": "IF25-21012", "nama": "Basis Data", "sks": 3},
    {"kode": "IF25-21099", "nama": "Kerja Praktik", "sks": 2},
]


class MatkulIn(BaseModel):
    kode: str = Field(..., min_length=2, max_length=20)
    nama: str = Field(..., min_length=3, max_length=100)
    sks: int = Field(..., ge=1, le=6)


class MatkulOut(MatkulIn):
    pass


@app.get("/")
def beranda():
    return {"pesan": "API KRS berjalan"}


@app.get("/halo/{nama}")
def halo(nama: str):
    return {"pesan": f"Halo, {nama}!"}


# TODO 1: GET /matkul dengan query sks (opsional) dan batas (bawaan 5 + A = 9)
@app.get("/matkul", response_model=list[MatkulOut])
def get_matkul(
    sks: int | None = None,
    batas: int = Query(default=BATAS_BAWAAN, ge=1),
):
    hasil = DATA
    if sks is not None:
        hasil = [m for m in hasil if m["sks"] == sks]
    return hasil[:batas]


# TODO 2: GET /matkul/{kode}, 404 bila tidak ada
@app.get("/matkul/{kode}", response_model=MatkulOut)
def get_matkul_by_kode(kode: str):
    for m in DATA:
        if m["kode"].lower() == kode.lower():
            return m
    raise HTTPException(status_code=404, detail="Mata kuliah tidak ditemukan")


# TODO 3: model MatkulIn dan POST /matkul (201, 409 bila kode sudah ada)
@app.post("/matkul", response_model=MatkulOut, status_code=status.HTTP_201_CREATED)
def create_matkul(payload: MatkulIn):
    if any(m["kode"].lower() == payload.kode.lower() for m in DATA):
        raise HTTPException(status_code=409, detail="Kode mata kuliah sudah ada")
    data = payload.model_dump()
    DATA.append(data)
    return data


# TODO 4: PUT /matkul/{kode} dan DELETE /matkul/{kode} (204)
@app.put("/matkul/{kode}", response_model=MatkulOut)
def update_matkul(kode: str, payload: MatkulIn):
    for idx, m in enumerate(DATA):
        if m["kode"].lower() == kode.lower():
            updated = payload.model_dump()
            DATA[idx] = updated
            return updated
    raise HTTPException(status_code=404, detail="Mata kuliah tidak ditemukan")


@app.delete("/matkul/{kode}", status_code=status.HTTP_204_NO_CONTENT)
def delete_matkul(kode: str):
    for idx, m in enumerate(DATA):
        if m["kode"].lower() == kode.lower():
            DATA.pop(idx)
            return
    raise HTTPException(status_code=404, detail="Mata kuliah tidak ditemukan")
