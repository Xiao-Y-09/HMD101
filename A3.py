import YanAPI
import time

YanAPI.yan_api_init("xxx.xxx.x.xxx") #my robot's IP

# 1. Say Hi
YanAPI.robot_say("Hi")

# 2. Turn on Red chest light
YanAPI.set_robot_led(type = 'button', color = 'red', mode = 'on')

# 3. move forward 3 steps in slow speed
YanAPI.control_motion_gait(speed_v = 1, speed_h = 0, steps = 3, period = 1)

# 4. Turn right
YanAPI.control_motion_gait(speed_v = 0, speed_h = 2, steps = 2, period = 1)

# 5. Say "It is so nice to meet you again, my Master100!"
YanAPI.robot_say("It is so nice to meet you again, my Master100!")