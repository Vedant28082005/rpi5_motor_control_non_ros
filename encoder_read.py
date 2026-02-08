from gpiozero import DigitalInputDevice
from time import sleep

# -------- ENCODER PINS (BCM) --------
ENC_A = DigitalInputDevice(17, pull_up=True)
ENC_B = DigitalInputDevice(27, pull_up=True)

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

# Trigger on both edges
ENC_A.when_activated = encoder_callback
ENC_A.when_deactivated = encoder_callback

print("Encoder reading started (CTRL+C to stop)")

try:
    while True:
        print("Encoder count:", count)
        sleep(0.1)

except KeyboardInterrupt:
    print("\nStopped")
