import YanAPI
import time

YanAPI.yan_api_init("xxx.xxx.x.xxx") #my robot's IP

print("Waiting for human gesture...")
time.sleep(2)

touch_result = YanAPI.get_sensors_touch()

if touch_result["code"] == 0:
    touch_list = touch_result["data"]["touch"]
    if len(touch_list) > 0 and touch_list[0]["value"] != 0:
        YanAPI.start_voice_tts("Thank you and Nice to touch me!")

distance_mm = YanAPI.get_sensors_infrared_value()

if distance_mm < 200:
    while YanAPI.get_sensors_infrared_value() < 200:
        # one step backward
        YanAPI.control_motion_gait(speed_v=-1, speed_h=0, steps=1, period=1)
        time.sleep(0.2)

    YanAPI.start_voice_tts("Danger!")

try:
    YanAPI.exit_motion_gait()
except:
    pass

YanAPI.start_voice_tts(
    "Thank you and do NOT harm me as Law number three of Robot Law to preserve myself."
)