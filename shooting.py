from abutton import *
from motor import *
from mdv2 import *
from servo import *
from drivebase import *
from yolo_uno import *

async def on_abutton_D3_pressed():
  robot.speed(40, min_speed=40)
  await robot.backward_for(13, unit=CM, then=BRAKE)
  motor5.run(50)  # Bật rulo cuộn bóng
  for count in range(4):
    await robot.backward_for(4, unit=CM, then=BRAKE)
  await robot.forward_for(5, unit=CM, then=BRAKE)
  await robot.turn_right_for(90, unit=DEGREE, then=STOP)
  await robot.backward_for(12, unit=CM, then=BRAKE)
  for count2 in range(4):
    await robot.backward_for(4, unit=CM, then=BRAKE)
  await asleep_ms(3000)

  await robot.forward_for(15, unit=CM, then=BRAKE)
  await robot.turn_left_for(91, unit=DEGREE, then=STOP)
  await robot.backward_for(5, unit=CM, then=BRAKE)

  motor6.run(100)
  await asleep_ms(800)

  for count3 in range(5):
    servo3.spin(60)
    await asleep_ms(600)   
    servo3.spin(0)
    await asleep_ms(400)

  servo3.spin(0)
  motor6.run(0)
  neopix.show(0, hex_to_rgb('#00ff00'))

  await robot.forward_for(10, unit=CM, then=BRAKE)
  await robot.turn_right_for(90, unit=DEGREE, then=STOP)
  await robot.forward_for(55, unit=CM, then=BRAKE)
  await asleep_ms(500)
  await robot.turn_right_for(91, unit=DEGREE, then=STOP)
  await servo2.run_angle(angle=90, speed=90)
  await asleep_ms(500)
  await robot.backward_for(30, unit=CM, then=BRAKE)
  await robot.forward_for(60, unit=CM, then=BRAKE)
  await servo2.run_angle(angle=0, speed=90)
  await robot.turn_left_for(180, unit=DEGREE, then=STOP)
  await robot.forward_for(45, unit=CM, then=BRAKE)
  await robot.turn_left_for(90, unit=DEGREE, then=STOP)
  await robot.forward_for(107, unit=CM, then=BRAKE)
  await robot.turn_left_for(90, unit=DEGREE, then=STOP)
  await robot.forward_for(10, unit=CM, then=BRAKE)
  await servo1.run_angle(angle=91, speed=90)
  await asleep_ms(1000)
  await robot.backward_for(30, unit=CM, then=BRAKE)
  await robot.forward_for(60, unit=CM, then=BRAKE)

btn_D3 = aButton(D3_PIN)
md_v2 = MotorDriverV2()
motor1 = DCMotor(md_v2, M1, reversed=False)
motor2 = DCMotor(md_v2, M2, reversed=False)
motor3 = DCMotor(md_v2, E1, reversed=False)
motor4 = DCMotor(md_v2, E2, reversed=False)
motor5 = DCMotor(md_v2, M3, reversed=False)
motor6 = DCMotor(md_v2, M4, reversed=False)
servo1 = Servo(md_v2, S1, 180)
servo2 = Servo(md_v2, S2, 180)
servo3 = Servo(md_v2, S3, 360)
servo4 = Servo(md_v2, S4, 180)
robot = DriveBase(MODE_4WD, m1=motor1, m2=motor2, m3=motor3, m4=motor4)

def deinit():
  btn_D3.deinit()
  robot.stop()
  motor5.run(0)
  motor6.run(0)
  servo3.spin(0)

import yolo_uno
yolo_uno.deinit = deinit

async def setup():
  print('App started')
  btn_D3.pressed(on_abutton_D3_pressed)
  motor3.set_encoder(rpm=350, ppr=11, gears=34)
  motor4.set_encoder(rpm=350, ppr=11, gears=34)
  servo1.limit(min=0, max=180)
  await servo1.run_angle(angle=0, speed=90)
  servo2.limit(min=0, max=180)
  await servo2.run_angle(angle=0, speed=90)
  servo4.limit(min=0, max=180)
  await servo4.run_angle(angle=0, speed=90)
  robot.use_gyro(False)
  robot.speed(70, min_speed=40)

async def main():
  await setup()
  while True:
    await asleep_ms(100)

run_loop(main())
