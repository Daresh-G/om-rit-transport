import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app.ai_utils import face_ai, generate_user_embedding, identify_face

def test_ai():
    print("Testing Face AI Utilities...")

    # 1. Generate embeddings for "two people"
    print("Generating embeddings...")
    emb1 = generate_user_embedding("person1.jpg")
    emb2 = generate_user_embedding("person2.jpg")
    emb1_copy = generate_user_embedding("person1.jpg") # Should match emb1

    print(f"Emb1 sample: {emb1[:5]}")
    print(f"Emb2 sample: {emb2[:5]}")

    # 2. Compare
    print("\nComparing faces...")
    match1, dist1 = face_ai.compare_faces(emb1, emb1_copy)
    print(f"Match same person: {match1} (dist: {dist1:.4f})")

    match2, dist2 = face_ai.compare_faces(emb1, emb2)
    print(f"Match different person: {match2} (dist: {dist2:.4f})")

    # 3. Identify
    print("\nIdentifying face in a crowd...")
    known_users = [(101, emb1), (102, emb2)]
    result = identify_face(emb1_copy, known_users)
    print(f"Identified User ID: {result} (Expected: 101)")

    if result == 101 and match1 and not match2:
        print("\nFace AI Verification Successful!")
    else:
        print("\nFace AI Verification Failed!")

if __name__ == "__main__":
    test_ai()
