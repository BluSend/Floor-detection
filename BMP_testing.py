import time
import board
import adafruit_bmp3xx

# Initialise I2C communication
i2c = board.I2C()

#BMP388 at address 0x77
bmp = adafruit_bmp3xx.BMP3XX_I2C(i2c, address=0x77)

print("BMP388 Test Started")

while True:
    pressure = bmp.pressure
    temperature = bmp.temperature

    print(f"Pressure: {pressure:.2f} hPa")
    print(f"Temperature: {temperature:.2f} °C")
    print("-----------------------")

    time.sleep(0.5)
