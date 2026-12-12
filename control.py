import time
import pifacedigitalio
import tinytuya
import json
brightness = 0

# Load configuration from config.json
# This is so the secret key is not in the code, but in a separate file that is not uploaded to github.
with open("config.json") as f:
    config = json.load(f)

# init for piface and tuya
rgblight = tinytuya.BulbDevice(config['id'], config['ip'], config['key'])
rgblight.set_version(3.5)
input_listener = pifacedigitalio.InputEventListener()

#this might work... need to test
def adjust_brightness():
    global brightness
    brightness += 100
    if brightness > 1000:
        brightness = 100

    rgblight.set_brightness(brightness)

def red_light():
    global brightness
    rgblight.set_brightness(brightness)
    rgblight.set_colour(255, 0, 0)

def green_light():
    global brightness
    rgblight.set_brightness(brightness)
    rgblight.set_colour(0, 255, 0)

def blue_light():
    global brightness
    rgblight.set_brightness(brightness)
    rgblight.set_colour(0, 0, 255)

input_listener.register(0, pifacedigitalio.IODIR_RISING_EDGE, lambda event: red_light())  # Red
input_listener.register(1, pifacedigitalio.IODIR_RISING_EDGE, lambda event: green_light())  # Green
input_listener.register(2, pifacedigitalio.IODIR_RISING_EDGE, lambda event: blue_light())  # Blue
input_listener.register(3, pifacedigitalio.IODIR_RISING_EDGE, lambda event: adjust_brightness())  # Bright
input_listener.activate()

try:
    while True:
        time.sleep(1)
except KeyboardInterrupt:
        input_listener.deactivate()