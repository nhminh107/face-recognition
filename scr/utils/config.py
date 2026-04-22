import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent
RAW_IMAGES_DIR = BASE_DIR / "data" / "raw_images"
EMBEDDINGS_DIR = BASE_DIR / "data" / "embeddings"

RAW_IMAGES_DIR.mkdir(parents=True, exist_ok=True)
EMBEDDINGS_DIR.mkdir(parents=True, exist_ok=True)

CHROMA_DB_PATH = str(EMBEDDINGS_DIR)
COLLECTION_NAME = "faces"

FACENET_THRESHOLD = 0.9
IMAGE_SIZE = 160

APP_TITLE = "Hệ thống Nhận diện khuôn mặt (ChromaDB)"
WINDOW_WIDTH = 1280
WINDOW_HEIGHT = 720