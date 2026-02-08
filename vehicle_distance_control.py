from gpiozero import DigitalOutputDevice, DigitalInputDevice, PWMOutputDevice
from time import sleep
import math

# ================= MOTOR PINS =================
# LEFT MOTOR (OUT1 / OUT2)
ENA = PWMOutputDevice(13, frequency=1000)
IN1 = DigitalOutputDevice(5)
IN2 = DigitalOutputDevice(6)

# RIGHT MOTOR (OUT3 / OUT4)
ENB = PWMOutputDevice(18, frequency=1000)
IN3 = DigitalOutputDevice(23)
IN4 = DigitalOutputDevice(24)

# ================= ENCODER PINS ===============
# LEFT ENCODER
ENC_L_A = DigitalInputDevice(17, pull_up=True)
ENC_L_B = DigitalInputDevice(27, pull_up=True)

# RIGHT ENCODER
ENC_R_A = DigitalInputDevice(22, pull_up=True)
ENC_R_B = DigitalInputDevice(10, pull_up=True)

# ================= ROBOT PARAMS ===============
WHEEL_DIAMETER_CM = 8.0      # same as Arduino
ENCODER_CPR = 255            # pulses per revolution
MOTOR_SPEED = 0.45           # reduce if overshoot

# ================= ENCODER VARS ===============
count_L = 0
count_R = 0

last_L = ENC_L_A.value
last_R = ENC_R_A.value

# ================= ENCODER CALLBACKS =========
def encoder_left():
    global count_L, last_L
    state = ENC_L_A.value
    if state != last_L:
        if ENC_L_B.value != state:
            count_L += 1
        else:
            count_L -= 1
        last_L = state

def encoder_right():
    global count_R, last_R
    state = ENC_R_A.value
    if state != last_R:
        if ENC_R_B.value != state:
            count_R += 1
        else:
            count_R -= 1
        last_R = state

ENC_L_A.when_activated = encoder_left
ENC_L_A.when_deactivated = encoder_left

ENC_R_A.when_activated = encoder_right
ENC_R_A.when_deactivated = encoder_right

# ================= FUNCTIONS ==================
def get_distance_cm():
    avg_count = (abs(count_L) + abs(count_R)) / 2
    return (avg_count / ENCODER_CPR) * (math.pi * WHEEL_DIAMETER_CM)

# ✅ CORRECTED FORWARD DIRECTION
def motors_forward():
    # LEFT MOTOR
    IN1.off()
    IN2.on()

    # RIGHT MOTOR
    IN3.off()
    IN4.on()

    ENA.value = MOTOR_SPEED
    ENB.value = MOTOR_SPEED

def motors_stop():
    ENA.value = 0
    ENB.value = 0
    IN1.off()
    IN2.off()
    IN3.off()
    IN4.off()

# ================= MAIN =======================
try:
    target_distance = float(input("Enter distance in cm: "))

    count_L = 0
    count_R = 0

    print("Vehicle moving FORWARD...")
    motors_forward()

    while True:
        dist = get_distance_cm()
        print(f"L: {count_L}  R: {count_R}  Dist: {dist:.2f} cm")

        if dist >= target_distance:
            break

        sleep(0.01)

    motors_stop()
    print(f"Target reached: {dist:.2f} cm")

except KeyboardInterrupt:
    motors_stop()
    print("\nStopped manually")
