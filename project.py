import time
import Adafruit_ADS1x15
from luma.oled.device import ssd1306
from luma.core.interface.serial import i2c
from w1thermsensor import W1ThermSensor

# Initialize the ADS1115 ADC
adc = Adafruit_ADS1x15.ADS1115()
GAIN = 1

# Initialize the temperature sensor
temperature_sensor = W1ThermSensor()

# Initialize the OLED display
serial = i2c(port=1, address=0x3C)
device = ssd1306(serial)

def read_ph():
    # Read the pH sensor value from ADS1115 A0
    value = adc.read_adc(0, gain=GAIN)
    # Convert the value to pH (this conversion depends on your specific sensor)
    ph = (value * 5.0 / 65535.0) * 3.5  # Example conversion
    return ph

def read_turbidity():
    # Read the turbidity sensor value from ADS1115 A1
    value = adc.read_adc(1, gain=GAIN)
    # Convert the value to turbidity (this conversion depends on your specific sensor)
    turbidity = (value * 5.0 / 65535.0) * 100  # Example conversion
    return turbidity

def read_temperature():
    # Read the temperature from the DS18B20 sensor
    temperature = temperature_sensor.get_temperature()
    return temperature

def display_data(ph, turbidity, temperature):
    # Clear the display
    device.clear()
    # Display the data
    device.text(f'pH: {ph:.2f}', 0, 0)
    device.text(f'Turbidity: {turbidity:.2f} NTU', 0, 10)
    device.text(f'Temp: {temperature:.2f} C', 0, 20)
    device.show()

try:
    while True:
        # Read sensor values
        ph_value = read_ph()
        turbidity_value = read_turbidity()
        temperature_value = read_temperature()

        # Display the values on the OLED
        display_data(ph_value, turbidity_value, temperature_value)

        # Wait for a second before the next reading
        time.sleep(1)

except KeyboardInterrupt:
    print("Program stopped by User")
