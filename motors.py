from gpiozero import DigitalOutputDevice, PWMOutputDevice
from time import sleep
from config import BASE_SPEED, TURN_SPEED

ENA = PWMOutputDevice(13, frequency=1000)
IN1 = DigitalOutputDevice(5)
IN2 = DigitalOutputDevice(6)

ENB = PWMOutputDevice(18, frequency=1000)
IN3 = DigitalOutputDevice(23)
IN4 = DigitalOutputDevice(24)

def forward(left, right):
    IN1.off(); IN2.on()
    IN3.off(); IN4.on()
    ENA.value = left
    ENB.value = right

def turn_left():
    IN1.off(); IN2.on()
    IN3.on();  IN4.off()
    ENA.value = TURN_SPEED
    ENB.value = TURN_SPEED

def stop():
    ENA.value = 0
    ENB.value = 0
    IN1.off(); IN2.off()
    IN3.off(); IN4.off()

def kick():
    forward(0.6, 0.6)
    sleep(0.15)
