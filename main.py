 # -*- coding: utf-8 -*-
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from pix2tex.cli import LatexOCR
from PIL import Image
import base64
import io

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

model = LatexOCR()

class ImageRequest(BaseModel):
    imageData: str

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/recognize")
def recognize(req: ImageRequest):
    try:
        base64_data = req.imageData.split(",")[1] if "," in req.imageData else req.imageData
        image_bytes = base64.b64decode(base64_data)
        image = Image.open(io.BytesIO(image_bytes))
        latex = model(image)
        return {"latex": latex}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
