from gpiozero import DigitalOutputDevice
from time import sleep

# ===== LEFT MOTOR =====
ENA = DigitalOutputDevice(13)
IN1 = DigitalOutputDevice(5)
IN2 = DigitalOutputDevice(6)

# ===== RIGHT MOTOR =====
ENB = DigitalOutputDevice(18)
IN3 = DigitalOutputDevice(23)
IN4 = DigitalOutputDevice(24)

print("FORWARD BOTH MOTORS")

# Left motor
ENA.on()
IN1.on()
IN2.off()

# Right motor
ENB.on()
IN3.on()
IN4.off()

sleep(20)

print("STOP")
ENA.off()
ENB.off()
IN1.off()
IN2.off()
IN3.off()
IN4.off()
