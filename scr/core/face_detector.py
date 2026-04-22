from facenet_pytorch import MTCNN
from PIL import Image

class FaceDetector:
    def __init__(self):
        self.detector = MTCNN(image_size=160, margin=20, keep_all=False)

    def get_face_tensor(self, frame):
        """
        INPUT: Ảnh thô (PIL Image hoặc Frame từ OpenCV)
        OUTPUT: Face Tensor để đưa vào FaceNet (InceptionResnetV1)
        """
        face_tensor = self.detector(frame)
        return face_tensor

    def get_face_box(self, frame):
        """
        INPUT: Ảnh thô
        OUTPUT: Tọa độ bounding box [x1, y1, x2, y2] để vẽ lên UI
        """
        boxes, probabilities = self.detector.detect(frame)
        if boxes is not None:
            return boxes[0] # Lấy tọa độ khuôn mặt đầu tiên
        return None