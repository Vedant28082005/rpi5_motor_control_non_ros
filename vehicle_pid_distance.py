from gpiozero import DigitalOutputDevice, DigitalInputDevice, PWMOutputDevice
from time import sleep
import math

# ================= MOTOR PINS =================
ENA = PWMOutputDevice(13, frequency=1000)
IN1 = DigitalOutputDevice(5)
IN2 = DigitalOutputDevice(6)

ENB = PWMOutputDevice(18, frequency=1000)
IN3 = DigitalOutputDevice(23)
IN4 = DigitalOutputDevice(24)

# ================= ENCODERS ===================
ENC_L_A = DigitalInputDevice(17, pull_up=True)
ENC_L_B = DigitalInputDevice(27, pull_up=True)

ENC_R_A = DigitalInputDevice(22, pull_up=True)
ENC_R_B = DigitalInputDevice(10, pull_up=True)

# ================= PARAMS =====================
WHEEL_DIAMETER_CM = 8.0
ENCODER_CPR = 255

BASE_SPEED = 0.6
MIN_SPEED  = 0.2
KP_DIST    = 0.02     # distance proportional gain
CORR_GAIN  = 0.0005   # straight-line correction

# ================= ENCODER VARS ===============
count_L = 0
count_R = 0
last_L = ENC_L_A.value
last_R = ENC_R_A.value

# ================= ENCODER CALLBACKS =========
def enc_L():
    global count_L, last_L
    s = ENC_L_A.value
    if s != last_L:
        count_L += -1 if ENC_L_B.value == s else 1
        last_L = s

def enc_R():
    global count_R, last_R
    s = ENC_R_A.value
    if s != last_R:
        count_R += -1 if ENC_R_B.value == s else 1
        last_R = s

ENC_L_A.when_activated = enc_L
ENC_L_A.when_deactivated = enc_L
ENC_R_A.when_activated = enc_R
ENC_R_A.when_deactivated = enc_R

# ================= FUNCTIONS ==================
def get_distance():
    avg = (abs(count_L) + abs(count_R)) / 2
    return (avg / ENCODER_CPR) * math.pi * WHEEL_DIAMETER_CM

def motors_forward(ls, rs):
    IN1.off(); IN2.on()
    IN3.off(); IN4.on()
    ENA.value = max(0, min(1, ls))
    ENB.value = max(0, min(1, rs))

def motors_stop():
    ENA.value = 0
    ENB.value = 0
    IN1.off(); IN2.off()
    IN3.off(); IN4.off()

# ================= MAIN =======================
try:
    target_cm = float(input("Enter distance in cm: "))
    count_L = 0
    count_R = 0

    print("PID distance control running...")

    while True:
        dist = get_distance()
        error = target_cm - dist

        if error <= 0:
            break

        base = KP_DIST * error
        base = max(MIN_SPEED, min(BASE_SPEED, base))

        diff = abs(count_L) - abs(count_R)

        left_speed  = base - diff * CORR_GAIN
        right_speed = base + diff * CORR_GAIN

        motors_forward(left_speed, right_speed)

        print(f"D:{dist:.2f}  E:{error:.2f}  L:{count_L} R:{count_R}")

        sleep(0.02)

    motors_stop()
    print("Target reached with PID")

except KeyboardInterrupt:
    motors_stop()
