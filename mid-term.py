"""
HMD101 – Midterm Project
Task 1: Programming Challenge (Fixed action sequence: Spin in circle)
Task 2: Sensor Integration (Touch + Infrared)

Author: Xiao Yang
"""

import YanAPI
import time

# ----------------------------------
# Initialization
# ----------------------------------
ROBOT_IP = "YOUR_ROBOT_IP"   # Replace with your robot IP
YanAPI.yan_api_init(ROBOT_IP)

SAFE_DISTANCE_MM = 200  # 20 cm = 200 mm


# ----------------------------------
# Helper Functions
# ----------------------------------

def is_touched() -> bool:
    """
    Read touch sensor value.
    Returns True if any touch button is pressed.
    """
    result = YanAPI.get_sensors_touch()

    if result["code"] != 0:
        return False

    touch_list = result["data"]["touch"]

    if len(touch_list) == 0:
        return False

    return touch_list[0]["value"] != 0


def get_infrared_distance() -> int:
    """
    Read infrared distance sensor.
    Return distance in millimeters.
    """
    return int(YanAPI.get_sensors_infrared_value())


def speak(text: str):
    """
    Text-to-speech output.
    """
    YanAPI.start_voice_tts(text, interrupt=True, timestamp=0)


def stop_robot():
    """
    Stop robot movement safely.
    """
    try:
        YanAPI.exit_motion_gait()
    except:
        pass


# ----------------------------------
# Task 1: Fixed Action Sequence – Spin in Circle
# ----------------------------------

speak("Hello! Watch me spin in a circle.")

# Spin by repeatedly turning in place
# speed_v = 0 (no forward movement)
# speed_h > 0 (rotational movement)
for i in range(6):
    YanAPI.control_motion_gait(speed_v=0, speed_h=2, steps=2, period=1)
    time.sleep(0.3)

speak("Now I will react to sensors.")

# ----------------------------------
# Task 2: Sensor Integration
# ----------------------------------

start_time = time.time()
RUN_TIME = 30  # Run behavior for 30 seconds

while time.time() - start_time < RUN_TIME:

    # If touch sensor is activated
    if is_touched():
        speak("Thank you and nice to touch me!")
        time.sleep(1)

    # If obstacle is too close
    distance = get_infrared_distance()

    if distance < SAFE_DISTANCE_MM:
        speak("Danger! Moving backward.")

        # Move backward until safe distance is reached
        while get_infrared_distance() < SAFE_DISTANCE_MM:
            YanAPI.control_motion_gait(speed_v=-1, speed_h=0, steps=1, period=1)
            time.sleep(0.2)

    time.sleep(0.1)

# Stop and final statement
stop_robot()

speak("Please do not harm me as Law number three of robot law to preserve myself.")
