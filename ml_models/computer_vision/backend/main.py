from pathlib import Path

import cv2
import numpy as np
from fastapi import FastAPI, File, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware

BASE_DIR = Path(__file__).resolve().parent
CASCADE_PATH = BASE_DIR / "haarcascade_frontalface_default.xml"
MAX_BYTES = 8 * 1024 * 1024   # 8 MB
MAX_SIDE = 1280               # se reduce la imagen si es más grande

face_cascade = cv2.CascadeClassifier(str(CASCADE_PATH))
if face_cascade.empty():
    raise RuntimeError(f"No se pudo cargar el clasificador: {CASCADE_PATH}")

app = FastAPI(title="API Detección de Rostros")

# El frontend vive en otro dominio (Vercel), por eso se habilita CORS.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def inicio():
    return {"mensaje": "API de detección de rostros activa", "docs": "/docs"}


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/detect")
async def detectar(file: UploadFile = File(...)):
    datos = await file.read()
    if len(datos) > MAX_BYTES:
        raise HTTPException(413, "La imagen supera los 8 MB.")

    imagen = cv2.imdecode(np.frombuffer(datos, np.uint8), cv2.IMREAD_COLOR)
    if imagen is None:
        raise HTTPException(400, "No se pudo leer la imagen. Usa JPG, PNG o WEBP.")

    alto, ancho = imagen.shape[:2]
    escala = min(1.0, MAX_SIDE / max(alto, ancho))
    if escala < 1.0:
        imagen = cv2.resize(imagen, None, fx=escala, fy=escala, interpolation=cv2.INTER_AREA)

    gris = cv2.equalizeHist(cv2.cvtColor(imagen, cv2.COLOR_BGR2GRAY))
    rostros = face_cascade.detectMultiScale(
        gris, scaleFactor=1.05, minNeighbors=4, minSize=(40, 40)
    )

    # Las coordenadas se devuelven respecto a la imagen original.
    return {
        "count": int(len(rostros)),
        "width": int(ancho),
        "height": int(alto),
        "faces": [
            {
                "x": int(x / escala),
                "y": int(y / escala),
                "w": int(w / escala),
                "h": int(h / escala),
            }
            for (x, y, w, h) in rostros
        ],
    }
