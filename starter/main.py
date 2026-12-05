from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="API KRS")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
    allow_headers=["*"],
)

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