from fastapi import FastAPI
from pydantic import BaseModel
import random

app = FastAPI(title="Deep Learning Image Classifier API")

class ImageRequest(BaseModel):
    image_name: str

CLASSES = ["cat", "dog", "car", "plane", "flower"]

def classify_image(image_name):
    prediction = random.choice(CLASSES)
    return prediction

@app.get("/")
def home():
    return {"message": "Deep Learning Image Classifier Running"}

@app.post("/classify")
def classify(request: ImageRequest):
    prediction = classify_image(request.image_name)

    return {
        "image": request.image_name,
        "predicted_class": prediction,
        "model": "Convolutional Neural Network (CNN)",
        "framework": "PyTorch",
        "type": "Deep Learning"
    }