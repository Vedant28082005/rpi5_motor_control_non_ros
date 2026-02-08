import math
import encoders
from config import WHEEL_DIAMETER_CM, WHEEL_BASE_CM, ENCODER_CPR

x = 0.0
y = 0.0
theta = 0.0   # radians

_prev_L = 0
_prev_R = 0

def reset():
    global x, y, theta, _prev_L, _prev_R
    x = 0.0
    y = 0.0
    theta = 0.0
    _prev_L = encoders.count_L
    _prev_R = encoders.count_R

def update():
    global x, y, theta, _prev_L, _prev_R

    cL = encoders.count_L
    cR = encoders.count_R

    dL_cnt = cL - _prev_L
    dR_cnt = cR - _prev_R

    _prev_L = cL
    _prev_R = cR

    dL = (dL_cnt / ENCODER_CPR) * math.pi * WHEEL_DIAMETER_CM
    dR = (dR_cnt / ENCODER_CPR) * math.pi * WHEEL_DIAMETER_CM

    dC = (dL + dR) / 2.0
    dTheta = (dR - dL) / WHEEL_BASE_CM

    theta += dTheta
    x += dC * math.cos(theta)
    y += dC * math.sin(theta)
