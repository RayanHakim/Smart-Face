import cv2
import os
from deepface import DeepFace

class FaceVerifier:
    def __init__(self, owner_image_path="owner.jpg"):
        self.owner_path = owner_image_path

    def is_owner_registered(self):
        return os.path.exists(self.owner_path)

    def verify_face(self, current_frame):
        if not self.is_owner_registered():
            return False
            
        try:
            result = DeepFace.verify(
                img1_path=current_frame,
                img2_path=self.owner_path,
                model_name="VGG-Face",
                distance_metric="cosine",
                enforce_detection=False
            )
            return result["verified"]
        except Exception as e:
            return False