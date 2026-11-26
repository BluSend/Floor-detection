import time
import board
import busio

from adafruit_lsm6ds.lsm6dso32 import LSM6DSO32

imu_i2c = busio.I2C(board.SCL, board.SDA) 
sensor = LSM6DSO32(imu_i2c)

while True:
    acceleration_x, acceleration_y, acceleration_z = sensor.acceleration
    print("Acceleration : ", acceleration_x, acceleration_y, acceleration_z)
    time.sleep(0.5)