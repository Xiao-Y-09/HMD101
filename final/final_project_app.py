import time
import cv2
import numpy as np

# ========== 1) Yanshee / YanAPI ==========
import YanAPI

ROBOT_IP = "xxx.xxx.x.xxx"  # <-- 改成你机器人的IP

def robot_init():
    # 初始化只做一次
    YanAPI.yan_api_init(ROBOT_IP)

def robot_tts(text: str):
    # 用机器人说话（比电脑音频更符合项目）
    try:
        YanAPI.start_voice_tts(text)
    except Exception as e:
        print("[WARN] TTS failed:", e)

def robot_wave():
    """
    尽量调用“现成挥手动作”，如果你的 YanAPI 没有该函数，就降级为 print。
    你后面有了正确动作接口名，再把这里替换成真实 wave 即可。
    """
    # 常见动作调用名（不同SDK可能不同）
    for fn_name in ("play_motion", "start_motion", "play_action", "start_action"):
        fn = getattr(YanAPI, fn_name, None)
        if callable(fn):
            # 常见动作名
            for motion_name in ("wave", "wave_hand", "hello", "greet"):
                try:
                    fn(motion_name)
                    print(f"[ACTION] robot {fn_name}('{motion_name}')")
                    return
                except Exception:
                    pass

    # 如果找不到动作接口，就先给出明确提示
    print("[ACTION] wave placeholder (no motion API found)")

# ========== 2) 识别逻辑（无需图片训练）：注册 + 直方图签名 ==========
THRESHOLD = 0.88          # 相似度阈值（先用这个；你以后有别人再调）
HIT_N = 10                # 连续满足N帧才算TARGET（更稳，防误触发）
COOLDOWN_SEC = 5.0        # 触发冷却时间

def face_signature(gray_face_200x200: np.ndarray) -> np.ndarray:
    # 灰度直方图签名（不需要训练数据）
    hist = cv2.calcHist([gray_face_200x200], [0], None, [64], [0, 256])
    hist = cv2.normalize(hist, hist).flatten()
    return hist.astype(np.float32)

# ========== 3) 主程序 ==========
def main():
    robot_init()
    print("Robot init OK.")

    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        raise RuntimeError("Cannot open camera (VideoCapture(0) failed)")

    face_cascade = cv2.CascadeClassifier(
        cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
    )

    target_sig = None
    hit_count = 0
    last_trigger_time = 0.0

    print("Keys: r=register target, c=clear target, q=quit")

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = face_cascade.detectMultiScale(gray, scaleFactor=1.2, minNeighbors=5)

        status = "NO_FACE"
        sim_text = ""

        if len(faces) > 0:
            # 只取第一个脸（单人项目更稳定）
            (x, y, w, h) = faces[0]
            roi = gray[y:y+h, x:x+w]
            roi = cv2.resize(roi, (200, 200))
            sig = face_signature(roi)

            if target_sig is None:
                status = "UNREGISTERED (press r)"
                hit_count = 0
            else:
                sim = cv2.compareHist(target_sig, sig, cv2.HISTCMP_CORREL)
                sim_text = f"sim={sim:.3f}"

                if sim >= THRESHOLD:
                    hit_count += 1
                else:
                    hit_count = 0

                if hit_count >= HIT_N:
                    status = "TARGET"
                    now = time.time()
                    if now - last_trigger_time >= COOLDOWN_SEC:
                        print("[EVENT] TARGET -> wave + tts")
                        robot_wave()
                        robot_tts("Hello! Nice to see you.")
                        last_trigger_time = now
                    hit_count = 0  # 触发一次后清零，防连发
                else:
                    status = "UNKNOWN"

            # 画框
            cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)

        # 화면文字
        cv2.putText(frame, f"{status} {sim_text} hit={hit_count}",
                    (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (255,255,255), 2)

        cv2.imshow("Final Project (Register Target)", frame)

        key = cv2.waitKey(1) & 0xFF
        if key == ord("q"):
            break
        elif key == ord("r"):
            if len(faces) > 0:
                (x, y, w, h) = faces[0]
                roi = gray[y:y+h, x:x+w]
                roi = cv2.resize(roi, (200, 200))
                target_sig = face_signature(roi)
                hit_count = 0
                print("[OK] Target registered from current face")
                robot_tts("Target registered.")
            else:
                print("[SKIP] No face to register")
        elif key == ord("c"):
            target_sig = None
            hit_count = 0
            print("[OK] Target cleared")
            robot_tts("Target cleared.")

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
