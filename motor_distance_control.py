from gpiozero import DigitalOutputDevice, DigitalInputDevice, PWMOutputDevice
from time import sleep
import math

# ================= MOTOR PINS =================
ENB = PWMOutputDevice(18, frequency=1000)
IN3 = DigitalOutputDevice(23)
IN4 = DigitalOutputDevice(24)

# ================= ENCODER PINS ===============
ENC_A = DigitalInputDevice(17, pull_up=True)
ENC_B = DigitalInputDevice(27, pull_up=True)

# ================= ROBOT PARAMS ===============
WHEEL_DIAMETER_CM = 8.0
ENCODER_CPR = 255
MOTOR_SPEED = 0.5   # reduce if overshoot

# ================= ENCODER VARS ===============
count = 0
last_state = ENC_A.value

def encoder_callback():
    global count, last_state
    state = ENC_A.value
    if state != last_state:
        if ENC_B.value != state:
            count += 1
        else:
            count -= 1
        last_state = state

ENC_A.when_activated = encoder_callback
ENC_A.when_deactivated = encoder_callback

# ================= FUNCTIONS ==================
def get_distance_cm():
    return (abs(count) / ENCODER_CPR) * (math.pi * WHEEL_DIAMETER_CM)

def motor_forward():
    IN3.on()
    IN4.off()
    ENB.value = MOTOR_SPEED

def motor_stop():
    ENB.value = 0
    IN3.off()
    IN4.off()

# ================= MAIN =======================
try:
    target_distance = float(input("Enter distance in cm: "))

    count = 0   # ✅ correct reset (NO global keyword)

    print("Motor running...")
    motor_forward()

    while True:
        dist = get_distance_cm()
        print(f"Distance: {dist:.2f} cm")

        if dist >= target_distance:
            break

        sleep(0.01)

    motor_stop()
    print(f"Target reached: {dist:.2f} cm")

except KeyboardInterrupt:
    motor_stop()
    print("\nStopped manually")
