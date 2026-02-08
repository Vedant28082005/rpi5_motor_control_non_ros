from gpiozero import DigitalInputDevice

ENC_L_A = DigitalInputDevice(17, pull_up=True)
ENC_L_B = DigitalInputDevice(27, pull_up=True)

ENC_R_A = DigitalInputDevice(22, pull_up=True)
ENC_R_B = DigitalInputDevice(10, pull_up=True)

count_L = 0
count_R = 0

last_L = ENC_L_A.value
last_R = ENC_R_A.value

def reset():
    global count_L, count_R
    count_L = 0
    count_R = 0

def left_cb():
    global count_L, last_L
    s = ENC_L_A.value
    if s != last_L:
        count_L += -1 if ENC_L_B.value == s else 1
        last_L = s

def right_cb():
    global count_R, last_R
    s = ENC_R_A.value
    if s != last_R:
        count_R += -1 if ENC_R_B.value == s else 1
        last_R = s

ENC_L_A.when_activated = left_cb
ENC_L_A.when_deactivated = left_cb
ENC_R_A.when_activated = right_cb
ENC_R_A.when_deactivated = right_cb
