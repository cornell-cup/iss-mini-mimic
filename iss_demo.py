from machine import Pin
from XRPLib.defaults import *
import time

# arm one
servo16 = Servo(16)
servo17 = Servo(17)
servo18 = Servo(18)
servo19 = Servo(19)

# arm two
servo15 = Servo(15)
servo14 = Servo(14)
servo13 = Servo(13)
servo12 = Servo(12)

servos = [servo16, servo17, servo18, servo19, servo15, servo14, servo13, servo12]

# canadian arm
servo20 = Servo(20)

"""
# n20 not using yet
motorL = DualPWMMotor(34, 35)
motorL.set_effort(0)

motorR = DualPWMMotor(32, 33)
motorR.set_effort(1)
"""

# move canadian arm + panels
while True:
    for servo in servos:
        servo.set_angle(0)
    servo20.set_angle(0)
    time.sleep(0.5)
    
    for servo in servos:
        servo.set_angle(90)
    servo20.set_angle(45)
    time.sleep(0.5)
    
    for servo in servos:
        servo.set_angle(180)
    servo20.set_angle(90)
    time.sleep(0.5)
    
    for servo in servos:
        servo.set_angle(90)
    servo20.set_angle(45)
    time.sleep(0.5)
