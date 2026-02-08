from gpiozero import LED
from time import sleep

ena = LED(18)  # using LED class to toggle ENA

print("ENA ON")
ena.on()
sleep(3)

print("ENA OFF")
ena.off()
sleep(3)

print("ENA BLINK")
for _ in range(5):
    ena.on()
    sleep(0.5)
    ena.off()
    sleep(0.5)

print("Done")
