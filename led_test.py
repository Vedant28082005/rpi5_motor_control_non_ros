from gpiozero import LED
from time import sleep

ena = LED(18)

print("ENA ON")
ena.on()
sleep(3)

print("ENA OFF")
ena.off()
