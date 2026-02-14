import cv2
import os
import pyttsx3

MODEL_PATH = "db/lbph_model.yml"

# 阈值：越小越像。你先用 60，后面我们再调。
THRESHOLD = 60

def speak(text: str):
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()

def main():
    if not os.path.exists(MODEL_PATH):
        raise RuntimeError("Model not found. Run: python train_lbph.py first")

    recognizer = cv2.face.LBPHFaceRecognizer_create()
    recognizer.read(MODEL_PATH)

    face_cascade = cv2.CascadeClassifier(
        cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
    )

    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        raise RuntimeError("Cannot open camera")

    greeted = False

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = face_cascade.detectMultiScale(gray, scaleFactor=1.2, minNeighbors=5)

        label_text = "No face"
        for (x, y, w, h) in faces[:1]:  # 只取一个脸
            roi = gray[y:y+h, x:x+w]
            roi = cv2.resize(roi, (200, 200))

            label, conf = recognizer.predict(roi)
            # LBPH 的 conf：越小越像
            if conf < THRESHOLD and label == 1:
                label_text = f"TARGET  conf={conf:.1f}"
                cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)

                if not greeted:
                    # 语音问候（先做这个）
                    speak("Hello! Nice to see you.")
                    greeted = True
            else:
                label_text = f"UNKNOWN conf={conf:.1f}"
                cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 0, 255), 2)
                greeted = False

        cv2.putText(frame, label_text, (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (255,255,255), 2)
        cv2.imshow("Live Face Check", frame)

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
