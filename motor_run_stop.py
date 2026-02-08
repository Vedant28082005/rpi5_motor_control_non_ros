from gpiozero import DigitalOutputDevice
from time import sleep

# -------- PIN CONFIG (BCM) --------
ENB = DigitalOutputDevice(18)   # Enable for OUT3/OUT4
IN3 = DigitalOutputDevice(23)
IN4 = DigitalOutputDevice(24)

def motor_run():
    ENB.on()
    IN3.on()
    IN4.off()

def motor_stop():
    ENB.off()
    IN3.off()
    IN4.off()

print("Motor RUN (OUT3/OUT4)")
motor_run()
sleep(5)

print("Motor STOP")
motor_stop()
