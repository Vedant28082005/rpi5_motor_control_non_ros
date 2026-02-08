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

ENCODER_CPR_EFFECTIVE = 1056
WHEEL_DIAMETER_CM = 8.0
WHEEL_BASE_CM = 14.0
TURN_SPEED = 0.4

def wheel_pulses(count):
    return abs(count)

angle = float(input("Enter turn angle (deg): "))

target_pulses = (
    WHEEL_BASE_CM * angle / 360
) * (
    ENCODER_CPR_EFFECTIVE / WHEEL_DIAMETER_CM
)

count_L = 0
count_R = 0

print(f"Target pulses: {target_pulses:.1f}")

# Turn left in place
IN1.off(); IN2.on()
IN3.on();  IN4.off()
ENA.value = TURN_SPEED
ENB.value = TURN_SPEED

while True:
    avg_pulses = (wheel_pulses(count_L) + wheel_pulses(count_R)) / 2
    print(f"L:{count_L} R:{count_R} Avg:{avg_pulses:.1f}")

    if avg_pulses >= target_pulses:
        break

    sleep(0.01)

motors_stop()
print("Turn complete")
