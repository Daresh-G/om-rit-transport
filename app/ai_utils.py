import cv2
import numpy as np
import os
import base64

class FaceAI:
    def __init__(self):
        # Lightweight Haar Cascade for face detection
        cascade_path = cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
        self.face_cascade = cv2.CascadeClassifier(cascade_path)

    def decode_image(self, base64_str):
        try:
            if ',' in base64_str:
                base64_str = base64_str.split(',')[1]

            # Ensure correct padding
            base64_str = base64_str.strip()
            missing_padding = len(base64_str) % 4
            if missing_padding:
                base64_str += '=' * (4 - missing_padding)

            img_data = base64.b64decode(base64_str)
            nparr = np.frombuffer(img_data, np.uint8)
            img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
            return img
        except Exception as e:
            print(f"Error decoding image: {e}")
            return None

    def get_descriptor(self, img):
        """Detects face and returns a normalized flat ROI."""
        if img is None:
            return None

        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        faces = self.face_cascade.detectMultiScale(gray, 1.1, 4)

        if len(faces) == 0:
            return None

        # Take the largest face area
        (x, y, w, h) = sorted(faces, key=lambda f: f[2]*f[3], reverse=True)[0]
        face_roi = gray[y:y+h, x:x+w]

        # Resize to fixed size for comparison (64x64)
        resized = cv2.resize(face_roi, (64, 64))
        # Normalize and flatten
        return (resized.flatten() / 255.0).tolist()

    def compare(self, desc1, desc2, threshold=0.4):
        """Compares two descriptors using Euclidean distance."""
        d1 = np.array(desc1)
        d2 = np.array(desc2)
        dist = np.linalg.norm(d1 - d2)
        # Normalize distance by sqrt of dimension
        norm_dist = dist / np.sqrt(len(d1))
        return norm_dist < threshold, norm_dist

face_ai = FaceAI()

def generate_user_embedding(base64_img):
    img = face_ai.decode_image(base64_img)
    return face_ai.get_descriptor(img)

def identify_face(captured_embedding, known_users):
    best_match = None
    min_dist = float('inf')

    for user_id, embedding in known_users:
        is_match, dist = face_ai.compare(captured_embedding, embedding)
        if is_match and dist < min_dist:
            min_dist = dist
            best_match = user_id

    return best_match
