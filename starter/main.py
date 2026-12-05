from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

app = FastAPI(title="API KRS")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class MatkulIn(BaseModel):
    kode: str = Field(pattern=r"^IF\d{2}-\d{5}$")
    nama: str = Field(min_length=3, max_length=100)
    sks: int = Field(ge=1, le=6)


class MatkulOut(BaseModel):
    kode: str
    nama: str
    sks: int

# Data sementara di list Python (dipindah ke PostgreSQL di P12)
db = [
    {"kode": "IF25-40204", "nama": "Sistem Informasi Kesehatan", "sks": 3},
    {"kode": "IF25-22014", "nama": "Pemrograman Aplikasi Web", "sks": 3},
    {"kode": "IF25-10102", "nama": "Algoritma dan Pemrograman", "sks": 4},
    {"kode": "IF25-20203", "nama": "Basis Data", "sks": 3},
    {"kode": "IF25-30305", "nama": "Jaringan Komputer", "sks": 2},
]

@app.get("/")
def beranda():
    return {"pesan": "API KRS berjalan"}

# TODO 1: GET /matkul, query sks opsional, batas bawaan 12
@app.get("/matkul")
def daftar(sks: int | None = None, batas: int = 12):
    hasil = [m for m in db if sks is None or m["sks"] == sks]
    return hasil[:batas]

# TODO 2: GET /matkul/{kode}, 404 bila tidak ada
@app.get("/matkul/{kode}")
def detail(kode: str):
    for m in db:
        if m["kode"] == kode:
            return m
    raise HTTPException(status_code=404, detail="Matkul tidak ditemukan")

# GET /halo/{nama}: membalas pesan sapaan
@app.get("/halo/{nama}")
def halo(nama: str):
    return {"pesan": f"Halo, {nama}!"}

# POST /matkul: tambah matkul baru, 201 bila berhasil, 409 bila kode sudah ada
@app.post("/matkul", status_code=201, response_model=MatkulOut)
def tambah(data: MatkulIn):
    for m in db:
        if m["kode"] == data.kode:
            raise HTTPException(status_code=409, detail="Kode matkul sudah ada")
    baru = data.model_dump()
    db.append(baru)
    return baru

# PUT /matkul/{kode}: ubah data matkul, 404 bila kode tidak ada
@app.put("/matkul/{kode}", response_model=MatkulOut)
def ubah(kode: str, data: MatkulIn):
    for i, m in enumerate(db):
        if m["kode"] == kode:
            db[i] = data.model_dump()
            return db[i]
    raise HTTPException(status_code=404, detail="Matkul tidak ditemukan")

# DELETE /matkul/{kode}: hapus matkul, 204 bila berhasil, 404 bila tidak ada
@app.delete("/matkul/{kode}", status_code=204)
def hapus(kode: str):
    for i, m in enumerate(db):
        if m["kode"] == kode:
            db.pop(i)
            return
    raise HTTPException(status_code=404, detail="Matkul tidak ditemukan")