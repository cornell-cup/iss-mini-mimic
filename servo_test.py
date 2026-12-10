from machine import Pin
from XRPLib.defaults import *

"""
servo16 = Servo(16)
servo17 = Servo(17)
servo18 = Servo(18)
servo19 = Servo(19)
servo15 = Servo(15)
servo14 = Servo(14)
servo13 = Servo(13)
servo12 = Servo(12)

servos = [servo16, servo17, servo18, servo19, servo15, servo14, servo13, servo12]
"""

motorL = DualPWMMotor(34, 35)
motorL.set_effort(0)

motorR = DualPWMMotor(32, 33)
motorR.set_effort(0)

"""
servo16.set_angle(0)
servo17.set_angle(0)
servo18.set_angle(0)
servo19.set_angle(0)
servo15.set_angle(0)
servo14.set_angle(0)
servo13.set_angle(0)
servo12.set_angle(0)
"""

