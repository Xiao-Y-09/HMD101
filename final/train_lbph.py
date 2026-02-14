import os
import cv2
import numpy as np

TARGET_DIR = "data/target"
UNKNOWN_DIR = "data/unknown"
OUT_MODEL = "db/lbph_model.yml"

def load_gray_images(folder):
    imgs = []
    for fn in os.listdir(folder):
        if not fn.lower().endswith((".jpg", ".jpeg", ".png")):
            continue
        path = os.path.join(folder, fn)
        img = cv2.imread(path)
        if img is None:
            continue
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        imgs.append(gray)
    return imgs

def main():
    os.makedirs("db", exist_ok=True)

    target = load_gray_images(TARGET_DIR)
    unknown = load_gray_images(UNKNOWN_DIR)

    if len(target) < 20:
        raise RuntimeError("Need >= 20 target photos in data/target")
    if len(unknown) < 10:
        print("[WARN] Need more unknown photos (>=10 recommended)")

    X = target + unknown
    y = [1] * len(target) + [0] * len(unknown)

    recognizer = cv2.face.LBPHFaceRecognizer_create()
    recognizer.train(X, np.array(y))
    recognizer.save(OUT_MODEL)

    print(f"Saved model: {OUT_MODEL}")
    print(f"target={len(target)}, unknown={len(unknown)}")

if __name__ == "__main__":
    main()
