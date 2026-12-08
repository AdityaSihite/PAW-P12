from fastapi import Depends, FastAPI, HTTPException, Response
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, ConfigDict, Field, field_validator
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Matkul

app = FastAPI(title="API KRS PostgreSQL")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class MatkulIn(BaseModel):
    kode: str = Field(..., min_length=3, max_length=12, examples=["IF25-22014"])
    nama: str = Field(..., min_length=3, max_length=100, examples=["Pengembangan Aplikasi Web"])
    sks: int = Field(..., ge=1, le=6, examples=[3])
    deskripsi: str | None = Field(default=None, examples=["Mata kuliah pengembangan web fullstack"])

    @field_validator("kode")
    @classmethod
    def bersihkan_kode(cls, v: str) -> str:
        cleaned = v.strip().upper()
        if len(cleaned) < 3:
            raise ValueError("Kode minimal 3 karakter")
        return cleaned

    @field_validator("nama")
    @classmethod
    def bersihkan_nama(cls, v: str) -> str:
        cleaned = v.strip()
        if len(cleaned) < 3:
            raise ValueError("Nama minimal 3 karakter")
        return cleaned


class MatkulOut(BaseModel):
    id: int
    kode: str
    nama: str
    sks: int
    deskripsi: str | None = None

    model_config = ConfigDict(from_attributes=True)


@app.get("/")
def beranda():
    return {"pesan": "API KRS PostgreSQL berjalan"}


@app.get("/matkul", response_model=list[MatkulOut])
def daftar_matkul(sks: int | None = None, batas: int = 9, db: Session = Depends(get_db)):
    query = db.query(Matkul)
    if sks is not None:
        query = query.filter(Matkul.sks == sks)
    return query.order_by(Matkul.id.asc()).limit(batas).all()


@app.get("/matkul/{kode}", response_model=MatkulOut)
def detail_matkul(kode: str, db: Session = Depends(get_db)):
    kode_cari = kode.strip().upper()
    mk = db.query(Matkul).filter(Matkul.kode == kode_cari).first()
    if not mk:
        raise HTTPException(status_code=404, detail=f"Mata kuliah '{kode_cari}' tidak ditemukan")
    return mk


@app.post("/matkul", response_model=MatkulOut, status_code=201)
def tambah_matkul(payload: MatkulIn, db: Session = Depends(get_db)):
    if db.query(Matkul).filter(Matkul.kode == payload.kode).first():
        raise HTTPException(status_code=409, detail=f"Kode '{payload.kode}' sudah terdaftar")
    mk_baru = Matkul(**payload.model_dump())
    db.add(mk_baru)
    db.commit()
    db.refresh(mk_baru)
    return mk_baru


@app.put("/matkul/{kode}", response_model=MatkulOut)
def ubah_matkul(kode: str, payload: MatkulIn, db: Session = Depends(get_db)):
    kode_cari = kode.strip().upper()
    mk = db.query(Matkul).filter(Matkul.kode == kode_cari).first()
    if not mk:
        raise HTTPException(status_code=404, detail=f"Mata kuliah '{kode_cari}' tidak ditemukan")
    if payload.kode != kode_cari and db.query(Matkul).filter(Matkul.kode == payload.kode).first():
        raise HTTPException(status_code=409, detail=f"Kode '{payload.kode}' sudah terdaftar")
    mk.kode = payload.kode
    mk.nama = payload.nama
    mk.sks = payload.sks
    mk.deskripsi = payload.deskripsi
    db.commit()
    db.refresh(mk)
    return mk


@app.delete("/matkul/{kode}", status_code=204)
def hapus_matkul(kode: str, db: Session = Depends(get_db)):
    kode_cari = kode.strip().upper()
    mk = db.query(Matkul).filter(Matkul.kode == kode_cari).first()
    if not mk:
        raise HTTPException(status_code=404, detail=f"Mata kuliah '{kode_cari}' tidak ditemukan")
    db.delete(mk)
    db.commit()
    return Response(status_code=204)