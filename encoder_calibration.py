from time import sleep
from gpiozero import DigitalInputDevice

ENC_A = DigitalInputDevice(17, pull_up=True)
ENC_B = DigitalInputDevice(27, pull_up=True)

count = 0
last = ENC_A.value

def cb():
    global count, last
    s = ENC_A.value
    if s != last:
        count += 1
        last = s

ENC_A.when_activated = cb
ENC_A.when_deactivated = cb

print("Rotate ONE FULL WHEEL revolution by hand")
print("Press Ctrl+C after exactly one wheel turn")

try:
    while True:
        print("Count:", count)
        sleep(0.2)
except KeyboardInterrupt:
    print("Final count:", count)
