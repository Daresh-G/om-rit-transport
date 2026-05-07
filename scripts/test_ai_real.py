import sys
import os
import base64
import numpy as np
import cv2

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from app.ai_utils import face_ai, generate_user_embedding, identify_face

def create_test_face_img(color=(255, 255, 255)):
    # Create a 200x200 image with a "face" circle
    img = np.zeros((200, 200, 3), dtype=np.uint8)
    cv2.circle(img, (100, 100), 50, color, -1) # Face
    cv2.circle(img, (80, 80), 5, (0,0,0), -1) # Eye 1
    cv2.circle(img, (120, 80), 5, (0,0,0), -1) # Eye 2
    cv2.rectangle(img, (80, 120), (120, 130), (0,0,0), -1) # Mouth
    _, buffer = cv2.imencode('.jpg', img)
    return base64.b64encode(buffer).decode('utf-8')

def test_ai_real():
    print("Testing Real AI Face Integration (with simulated images)...")

    # 1. Create two slightly different "faces"
    img1 = create_test_face_img()
    img2 = create_test_face_img(color=(200, 200, 200))

    # 2. Extract descriptors
    print("Extracting descriptors...")
    desc1 = generate_user_embedding(img1)
    desc2 = generate_user_embedding(img2)

    if desc1 is None or desc2 is None:
        print("Face detection failed! Check create_test_face_img drawing.")
        return

    print(f"Desc1 size: {len(desc1)}")

    # 3. Compare
    print("\nComparing...")
    match_same, dist_same = face_ai.compare(desc1, desc1)
    match_diff, dist_diff = face_ai.compare(desc1, desc2)

    print(f"Same image match: {match_same} (dist: {dist_same:.4f})")
    print(f"Different image match: {match_diff} (dist: {dist_diff:.4f})")

    # 4. Identify
    known = [(1, desc1), (2, desc2)]
    result = identify_face(desc1, known)
    print(f"Identified ID: {result} (Expected: 1)")

    if result == 1 and match_same and dist_same < 0.1:
        print("\nReal AI Integration Verification Successful!")
    else:
        print("\nReal AI Integration Verification Failed!")

if __name__ == "__main__":
    test_ai_real()
