import time
import cv2
import numpy as np
import pyttsx3

def yanshee_wave():
    print("[ACTION] Yanshee wave() called")

def speak(text: str):
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()

def face_signature(gray_face_200x200: np.ndarray) -> np.ndarray:
    # 用灰度直方图做“签名”（不需要训练数据）
    hist = cv2.calcHist([gray_face_200x200], [0], None, [64], [0, 256])
    hist = cv2.normalize(hist, hist).flatten()
    return hist

def main():
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        raise RuntimeError("Cannot open camera")

    face_cascade = cv2.CascadeClassifier(
        cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
    )

    target_sig = None  # 目标人的签名（按 r 注册）
    cooldown_sec = 5.0
    last_trigger_time = 0.0

    print("Press: r=register target, c=clear target, q=quit")

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = face_cascade.detectMultiScale(gray, scaleFactor=1.2, minNeighbors=5)

        status = "NO_FACE"
        conf_text = ""

        if len(faces) > 0:
            (x, y, w, h) = faces[0]
            roi = gray[y:y+h, x:x+w]
            roi = cv2.resize(roi, (200, 200))
            sig = face_signature(roi)

            if target_sig is None:
                status = "UNREGISTERED (press r)"
            else:
                # 用直方图相关性作为相似度（越接近 1 越像）
                sim = cv2.compareHist(target_sig.astype(np.float32), sig.astype(np.float32), cv2.HISTCMP_CORREL)
                conf_text = f"sim={sim:.3f}"

                # 阈值：先用 0.85，后面可调
                if sim >= 0.85:
                    status = "TARGET"
                    now = time.time()
                    if now - last_trigger_time >= cooldown_sec:
                        print("[EVENT] TARGET -> trigger wave + greet")
                        yanshee_wave()
                        speak("Hello! Nice to see you.")
                        last_trigger_time = now
                else:
                    status = "UNKNOWN"

            # 画框
            cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)

        # 显示状态
        cv2.putText(frame, f"{status} {conf_text}", (10, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (255,255,255), 2)

        cv2.imshow("Camera (Register Target)", frame)

        key = cv2.waitKey(1) & 0xFF
        if key == ord("q"):
            break
        elif key == ord("r"):
            if len(faces) > 0:
                (x, y, w, h) = faces[0]
                roi = gray[y:y+h, x:x+w]
                roi = cv2.resize(roi, (200, 200))
                target_sig = face_signature(roi)
                print("[OK] Target registered from current face")
            else:
                print("[SKIP] No face to register")
        elif key == ord("c"):
            target_sig = None
            print("[OK] Target cleared")

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
