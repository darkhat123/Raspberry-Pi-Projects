import time
import RPi.GPIO as GPIO
from smbus2 import SMBus
import bme280

# ==== I2C setup ====
bus = SMBus(1)
BME280_ADDR = 0x77
bme280.load_calibration_params(bus, BME280_ADDR)

# ==== GPIO setup ====
FAN_PIN = 18  
GPIO.setmode(GPIO.BCM)
GPIO.setup(FAN_PIN, GPIO.OUT)
GPIO.output(FAN_PIN, GPIO.LOW)  # start with fan OFF

def read_temperature():
    data = bme280.sample(bus, BME280_ADDR)
    return data.temperature

try:
    while True:
        temp = read_temperature()
        print(f"Temperature: {temp:.2f} C")

        if temp > 25.0:
            print("Temperature above 25°C, turning fan ON.")
            GPIO.output(FAN_PIN, GPIO.HIGH)  # turn fan ON
            # Keep fan on until temperature drops below 24
            while temp > 25.0:
                time.sleep(2)
                temp = read_temperature()
                print(f"Cooling... Temperature: {temp:.2f} C")
            print("Temperature below 25°C, turning fan OFF.")
            GPIO.output(FAN_PIN, GPIO.LOW)   # turn fan OFF

        else:
            GPIO.output(FAN_PIN, GPIO.LOW)  # ensure fan is OFF if temp <=24

        time.sleep(5)

except KeyboardInterrupt:
    print("Program stopped by user")
finally:
    GPIO.output(FAN_PIN, GPIO.LOW)
    GPIO.cleanup()
