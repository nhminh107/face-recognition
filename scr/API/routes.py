from fastapi import  APIRouter, UploadFile, File, Depends
import io
from PIL import Image
from scr.core.recognizer import FaceRecognizer
from scr.core.face_detector import FaceDetector
from pydantic import BaseModel

class Info(BaseModel):
    id:str
    name:str

router = APIRouter()
recognizer = FaceRecognizer()
detector = FaceDetector()

@router.post("/create-face")
async def create_face_endpoint(
        id: str = Form(...),
        name: str = Form(...),
        file: UploadFile = File(...)
):
    image_data = await file.read()
    img = Image.open(io.BytesIO(image_data))

    recognizer.add_face_to_db(
        face_id=id,
        face_name=name,
        face_tensor=detector.get_face_tensor(img)
    )

    return {"status": "received", "name": name}

@router.post("/verify")
async def verify_face(
        file: UploadFile = File(...)
):
    image_data =  await file.read()
    img = Image.open(io.BytesIO(image_data))

    id, name = recognizer.face_recognizer(detector.get_face_tensor(img))

    return {"id": id, "name": name}
