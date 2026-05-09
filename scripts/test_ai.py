import sys
import os
import base64
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app.ai_utils import face_ai, identify_face

def test_ai():
    print("Testing Face AI Utilities...")

    # Mocking the embedding to be a list of 4096 floats
    # (The AI utils generate 64x64=4096 descriptors)
    emb1 = [0.1] * 4096
    emb2 = [0.9] * 4096
    emb1_copy = [0.11] * 4096 # Close to emb1

    print(f"Emb1 sample: {emb1[:5]}")
    print(f"Emb2 sample: {emb2[:5]}")

    # 1. Compare
    print("\nComparing faces...")
    match1, dist1 = face_ai.compare(emb1, emb1_copy)
    print(f"Match same person: {match1} (dist: {dist1:.4f})")

    match2, dist2 = face_ai.compare(emb1, emb2)
    print(f"Match different person: {match2} (dist: {dist2:.4f})")

    # 2. Identify
    print("\nIdentifying face in a crowd...")
    known_users = [(101, emb1), (102, emb2)]
    result = identify_face(emb1_copy, known_users)
    print(f"Identified User ID: {result} (Expected: 101)")

    # 3. Test decode_image padding robustness
    print("\nTesting decode_image padding...")
    # Tiny 1x1 PNG base64 without enough padding
    bad_padding_b64 = "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mP8/5+hHgAHggJ/PchI7wAAAABJRU5ErkJggg"
    try:
        decoded = face_ai.decode_image(bad_padding_b64)
        print(f"Decoded with auto-padding: {decoded is not None}")
    except Exception as e:
        print(f"Decoded failed: {e}")

    if result == 101 and match1 and not match2:
        print("\nFace AI Verification Successful!")
    else:
        print("\nFace AI Verification Failed!")

if __name__ == "__main__":
    test_ai()
