# main.py - il server per lo spazio di frenata
import joblib
import pandas as pd
from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")

modello = joblib.load("modello_frenata.joblib")

class Auto(BaseModel):
    velocita_kmh: float
    peso_kg: float
    eta_pneumatici_anni: float

@app.get("/")
def home():
    return FileResponse("static/index.html")

@app.get("/ping")
def ping():
    return {"risposta": "pong"}

@app.post("/previsione")
def previsione(auto: Auto):
    dati = pd.DataFrame([auto.model_dump()])
    spazio = modello.predict(dati)[0]
    return {"spazio_frenata_m": round(float(spazio), 1)}