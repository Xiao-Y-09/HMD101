# app.py
# 先不做真实识别：用键盘模拟 TARGET/UNKNOWN
# 按 t = 识别到目标人
# 按 u = 陌生人
# 按 q = 退出

import time
import pyttsx3

# === TODO: 这里以后替换成真实 Yanshee API ===
def yanshee_wave():
    # 先用 print 模拟“挥手动作”
    print("[ACTION] Yanshee wave() called")

def speak(text: str):
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()

def on_recognized_target():
    # 防止一直重复触发（冷却时间）
    yanshee_wave()
    speak("Hello! Nice to see you.")

def on_unknown():
    # 你也可以选择陌生人时说一句
    print("[INFO] Unknown person, no greeting.")

def main():
    print("Press: t=target, u=unknown, q=quit")
    last_trigger_time = 0.0
    cooldown_sec = 5.0  # 5秒内不重复问候

    while True:
        key = input(">> ").strip().lower()

        if key == "q":
            break

        if key == "t":
            now = time.time()
            if now - last_trigger_time >= cooldown_sec:
                on_recognized_target()
                last_trigger_time = now
            else:
                print("[INFO] In cooldown, skip greeting.")

        elif key == "u":
            on_unknown()
        else:
            print("[INFO] Unknown command. Use t/u/q.")

if __name__ == "__main__":
    main()
