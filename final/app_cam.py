
import time
import cv2
import pyttsx3

# === TODO: 以后替换成真实 Yanshee API ===
def yanshee_wave():
    print("[ACTION] Yanshee wave() called")

def speak(text: str):
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()

def main():
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        raise RuntimeError("Cannot open camera (VideoCapture(0) failed)")

    face_cascade = cv2.CascadeClassifier(
        cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
    )

    cooldown_sec = 5.0
    last_trigger_time = 0.0

    print("Camera started. Press q to quit.")

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = face_cascade.detectMultiScale(gray, scaleFactor=1.2, minNeighbors=5)

        now = time.time()

        # 只要检测到“有脸”，就当作 target（先把流程跑通）
        if len(faces) > 0 and (now - last_trigger_time) >= cooldown_sec:
            print("[EVENT] Face detected -> trigger wave + greet")
            yanshee_wave()
            speak("Hello! Nice to see you.")
            last_trigger_time = now

        # 画框方便你看到检测效果
        for (x, y, w, h) in faces[:1]:
            cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)

        cv2.imshow("Camera (Face Detect Stub)", frame)

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
