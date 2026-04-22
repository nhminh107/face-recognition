from PIL import Image
from facenet_pytorch import InceptionResnetV1
import chromadb
from scr.utils import config

class FaceRecognizer:
    def __init__(self):
        self.model = InceptionResnetV1(pretrained='vggface2').eval()
        self.client = chromadb.PersistentClient(path=config.CHROMA_DB_PATH)
        self.collection = self.client.get_or_create_collection(name=config.COLLECTION_NAME)

    def add_face_to_db(self, face_id, face_name, face_tensor):
        """
        INPUT: face_id, face_name, face_tensor (lấy từ FaceDetector)
        OUTPUT: Lưu vào ChromaDB
        """
        if face_tensor is not None:
            embedding = self.model(face_tensor.unsqueeze(0)).detach().numpy().flatten()

            # Lưu vào Database
            self.collection.add(
                embeddings=[embedding.tolist()],
                metadatas=[{"name": face_name}],
                ids=[face_id]
            )
            return True
        return False

    def face_recognizer(self, face_tensor):
        """INPUT: face_tensor of frame with face from camera
            OUTPUT: name, id """
        embedding = self.model(face_tensor.unsqueeze(0)).detach().numpy().flatten()

        result = self.collection.query(
            query_embeddings=[embedding.tolist()],
            n_results = 1
        )

        if not result['ids'][0]:
            return -1

        distance = result['distances'][0][0]

        if distance < config.FACENET_THRESHOLD:
            id = result['ids'][0][0]
            name = result['metadatas'][0][0]['name']
            return name, id
        else :
            return None

