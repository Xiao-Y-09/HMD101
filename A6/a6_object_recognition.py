import argparse
import cv2
import numpy as np
import tensorflow as tf

from tensorflow.keras.applications.mobilenet_v2 import (
    MobileNetV2, preprocess_input, decode_predictions
)

def capture_from_webcam():
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        raise RuntimeError("Cannot open webcam (VideoCapture(0) failed).")

    ret, frame = cap.read()
    cap.release()

    if not ret or frame is None:
        raise RuntimeError("Failed to capture image from webcam.")

    return frame

def load_from_file(path):
    img = cv2.imread(path)
    if img is None:
        raise RuntimeError(f"Cannot read image file: {path}")
    return img

def recognize_object_bgr(model, bgr_img):
    # MobileNetV2 expects RGB 224x224
    rgb = cv2.cvtColor(bgr_img, cv2.COLOR_BGR2RGB)
    resized = cv2.resize(rgb, (224, 224), interpolation=cv2.INTER_AREA)

    x = np.expand_dims(resized, axis=0).astype(np.float32)
    x = preprocess_input(x)

    preds = model.predict(x, verbose=0)
    top1 = decode_predictions(preds, top=1)[0][0]  # (class_id, name, prob)
    class_name = top1[1]
    confidence = float(top1[2])
    return class_name, confidence

def draw_result(bgr_img, class_name, confidence):
    out = bgr_img.copy()
    text = f"{class_name}  ({confidence*100:.1f}%)"
    cv2.putText(out, text, (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX, 1.0, (0, 255, 0), 2, cv2.LINE_AA)
    return out

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", required=True,
                        help="webcam OR path to an image file (e.g., input.jpg)")
    parser.add_argument("--save", default="output.jpg",
                        help="output image file name")
    args = parser.parse_args()

    # 1) Load a pre-trained model (TensorFlow / Keras)
    model = MobileNetV2(weights="imagenet")

    # 2) Capture image
    if args.source.lower() == "webcam":
        img = capture_from_webcam()
    else:
        img = load_from_file(args.source)

    # 3) Process image to recognize object
    class_name, confidence = recognize_object_bgr(model, img)

    # 4) Print recognized object name
    print("Recognized object:", class_name)
    print("Confidence:", f"{confidence*100:.2f}%")

    # 5) Display / save highlighted result
    result_img = draw_result(img, class_name, confidence)
    cv2.imwrite(args.save, result_img)
    cv2.imshow("A6 Object Recognition Result", result_img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
