from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional
import sqlite3
from fastapi.middleware.cors import CORSMiddleware
from datetime import datetime

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

DB_PATH = "kultur_arsivi.db"

def kesin_db_baslat():
    conn = sqlite3.connect(DB_PATH)
    kursor = conn.cursor()
    # kullanici_adi ve ilerleme sütunları eklendi
    kursor.execute('''
        CREATE TABLE IF NOT EXISTS icerikler (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            kullanici_adi TEXT,
            tur TEXT,
            baslik TEXT,
            yazar_yonetmen TEXT,
            puan INTEGER,
            notlar TEXT,
            kapak_url TEXT,
            durum TEXT,
            ilerleme TEXT,
            eklenme_tarihi TEXT
        )
    ''')
    conn.commit()
    conn.close()
    print("🚀 Kültür Portalı Veritabanı Hazır!")

kesin_db_baslat()

class IcerikSemasi(BaseModel):
    kullanici_adi: str
    tur: str
    baslik: str
    yazar_yonetmen: str
    puan: int
    notlar: Optional[str] = None
    kapak_url: Optional[str] = "https://via.placeholder.com/250x350"
    durum: str = "Devam Ediyor"
    ilerleme: Optional[str] = ""

def db_sorgu(sorgu, parametre=()):
    conn = sqlite3.connect(DB_PATH)
    kursor = conn.cursor()
    kursor.execute(sorgu, parametre)
    sonuc = kursor.fetchall()
    conn.commit()
    conn.close()
    return sonuc

@app.get("/arsiv/{kullanici}")
def arsivi_getir(kullanici: str, tur: Optional[str] = None):
    if tur and tur != "Hepsi":
        veriler = db_sorgu("SELECT * FROM icerikler WHERE kullanici_adi = ? AND tur = ? ORDER BY id DESC", (kullanici, tur))
    else:
        veriler = db_sorgu("SELECT * FROM icerikler WHERE kullanici_adi = ? ORDER BY id DESC", (kullanici,))
    
    return [
        {
            "id": v[0], "kullanici": v[1], "tur": v[2], "baslik": v[3], 
            "yazar_yonetmen": v[4], "puan": v[5], "notlar": v[6], 
            "kapak_url": v[7], "durum": v[8], "ilerleme": v[9], "eklenme_tarihi": v[10]
        } for v in veriler
    ]

@app.post("/ekle")
def icerik_ekle(gelen: IcerikSemasi):
    try:
        tarih = datetime.now().strftime("%d.%m.%Y")
        db_sorgu(
            "INSERT INTO icerikler (kullanici_adi, tur, baslik, yazar_yonetmen, puan, notlar, kapak_url, durum, ilerleme, eklenme_tarihi) VALUES (?,?,?,?,?,?,?,?,?,?)",
            (gelen.kullanici_adi, gelen.tur, gelen.baslik, gelen.yazar_yonetmen, gelen.puan, gelen.notlar, gelen.kapak_url, gelen.durum, gelen.ilerleme, tarih)
        )
        return {"mesaj": "Başarıyla eklendi!"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.delete("/sil/{id}")
def icerik_sil(id: int):
    db_sorgu("DELETE FROM icerikler WHERE id = ?", (id,))
    return {"mesaj": "Silindi."}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
