from fastapi import APIRouter, UploadFile, File
from PIL import Image
import io

from app.utils.preprocess import preprocess_image
from app.services.species_predict import predict_species

router = APIRouter()

@router.post("/predict")
async def predict(file: UploadFile = File(...)):

    contents = await file.read()
    image = Image.open(io.BytesIO(contents))

    image_batch = preprocess_image(image)

    result = predict_species(image_batch)

    return result
