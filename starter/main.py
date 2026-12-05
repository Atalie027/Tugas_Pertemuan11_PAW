from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="API KRS")

@app.get("/")
def beranda():
    return {"pesan": "API KRS berjalan"}

app.add_middleware(
   CORSMiddleware,
  allow_origins=["http://localhost:3000"],
   allow_methods=["*"],
   allow_headers=["*"],
)