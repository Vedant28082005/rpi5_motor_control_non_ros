from gpiozero import DigitalOutputDevice, DigitalInputDevice, PWMOutputDevice
from time import sleep
import math

# ===================== CALIBRATED CONSTANTS =====================
WHEEL_DIAMETER_CM = 8.0
WHEEL_BASE_CM = 14.0
ENCODER_CPR = 1056        # MEASURED (one wheel revolution)
BASE_SPEED = 0.65         # normal running speed
MIN_SPEED = 0.35          # must overcome L298N dead-zone
KP_DIST = 0.02            # distance P gain
CORR_GAIN = 0.0005        # straight-line correction
TURN_SPEED = 0.45         # turning speed

# ===================== MOTOR PINS ==============================
ENA = PWMOutputDevice(13, frequency=1000)
IN1 = DigitalOutputDevice(5)
IN2 = DigitalOutputDevice(6)

ENB = PWMOutputDevice(18, frequency=1000)
IN3 = DigitalOutputDevice(23)
IN4 = DigitalOutputDevice(24)

# ===================== ENCODER PINS ============================
ENC_L_A = DigitalInputDevice(17, pull_up=True)
ENC_L_B = DigitalInputDevice(27, pull_up=True)

ENC_R_A = DigitalInputDevice(22, pull_up=True)
ENC_R_B = DigitalInputDevice(10, pull_up=True)

# ===================== ENCODER VARIABLES =======================
count_L = 0
count_R = 0
last_L = ENC_L_A.value
last_R = ENC_R_A.value

# ===================== ENCODER CALLBACKS =======================
def enc_L():
    global count_L, last_L
    s = ENC_L_A.value
    if s != last_L:
        if ENC_L_B.value == s:
            count_L -= 1
        else:
            count_L += 1
        last_L = s

def enc_R():
    global count_R, last_R
    s = ENC_R_A.value
    if s != last_R:
        if ENC_R_B.value == s:
            count_R -= 1
        else:
            count_R += 1
        last_R = s

ENC_L_A.when_activated = enc_L
ENC_L_A.when_deactivated = enc_L
ENC_R_A.when_activated = enc_R
ENC_R_A.when_deactivated = enc_R

# ===================== UTILITY FUNCTIONS =======================
def reset_encoders():
    global count_L, count_R
    count_L = 0
    count_R = 0

def get_distance_cm():
    avg = (abs(count_L) + abs(count_R)) / 2
    return (avg / ENCODER_CPR) * math.pi * WHEEL_DIAMETER_CM

def motors_forward(ls, rs):
    IN1.off()
    IN2.on()
    IN3.off()
    IN4.on()
    ENA.value = max(0, min(1, ls))
    ENB.value = max(0, min(1, rs))

def motors_turn_left():
    IN1.off()
    IN2.on()
    IN3.on()
    IN4.off()
    ENA.value = TURN_SPEED
    ENB.value = TURN_SPEED

def motors_stop():
    ENA.value = 0
    ENB.value = 0
    IN1.off()
    IN2.off()
    IN3.off()
    IN4.off()

def motor_kick():
    motors_forward(0.6, 0.6)
    sleep(0.15)

# ===================== MOVE DISTANCE ===========================
def move_distance(target_cm):
    reset_encoders()
    print(f"Moving {target_cm} cm")

    motor_kick()

    while True:
        dist = get_distance_cm()
        error = target_cm - dist

        if error <= 0:
            break

        base = KP_DIST * error
        if base < MIN_SPEED:
            base = MIN_SPEED
        if base > BASE_SPEED:
            base = BASE_SPEED

        diff = abs(count_L) - abs(count_R)
        left_speed = base - diff * CORR_GAIN
        right_speed = base + diff * CORR_GAIN

        motors_forward(left_speed, right_speed)

        print(f"D:{dist:.2f}  L:{count_L} R:{count_R}")
        sleep(0.02)

    motors_stop()
    print("Distance reached")

# ===================== TURN LEFT ===============================
def turn_left(angle_deg):
    reset_encoders()

    target_pulses = (WHEEL_BASE_CM * angle_deg / 360.0) * (ENCODER_CPR / WHEEL_DIAMETER_CM)
    print(f"Turning {angle_deg}°  Target pulses: {target_pulses:.1f}")

    motors_turn_left()

    while True:
        avg = (abs(count_L) + abs(count_R)) / 2
        print(f"L:{count_L} R:{count_R} Avg:{avg:.1f}")

        if avg >= target_pulses:
            break

        sleep(0.01)

    motors_stop()
    print("Turn complete")

# ===================== MAIN MENU ===============================
try:
    while True:
        print("\n--- ROBOT MOTION MENU ---")
        print("1 → Move distance (cm)")
        print("2 → Turn left (degrees)")
        print("q → Quit")

        choice = input("Select: ").strip()

        if choice == "1":
            d = float(input("Distance (cm): "))
            move_distance(d)

        elif choice == "2":
            a = float(input("Angle (deg): "))
            turn_left(a)

        elif choice.lower() == "q":
            break

except KeyboardInterrupt:
    motors_stop()
    print("\nStopped safely")
