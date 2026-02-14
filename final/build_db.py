import os
import pickle
import numpy as np
import face_recognition

DATA_DIR = "data/target"
OUT_PATH = "db/target_embeddings.pkl"

def main():
    embeddings = []

    for fn in os.listdir(DATA_DIR):
        if not fn.lower().endswith((".jpg", ".jpeg", ".png")):
            continue

        path = os.path.join(DATA_DIR, fn)
        img = face_recognition.load_image_file(path)

        # 找脸的位置（检测）
        locs = face_recognition.face_locations(img)
        if len(locs) != 1:
            print(f"[SKIP] {fn}: found {len(locs)} faces (need exactly 1)")
            continue

        # 提取 embedding（128维向量）
        enc = face_recognition.face_encodings(img, known_face_locations=locs)[0]
        embeddings.append(enc)

        print(f"[OK] {fn}")

    if not embeddings:
        raise RuntimeError("No valid face embeddings were generated. Check your photos.")

    os.makedirs("db", exist_ok=True)
    with open(OUT_PATH, "wb") as f:
        pickle.dump(np.array(embeddings), f)

    print(f"\nSaved {len(embeddings)} embeddings to {OUT_PATH}")

if __name__ == "__main__":
    main()
