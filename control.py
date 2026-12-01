import time
import pifacedigitalio
import tinytuya
import json

# Load configuration from config.json
# This is so the secret key is not in the code, but in a separate file that is not uploaded to github.
with open("config.json") as f:
    cfg = json.load(f)

# init for piface and tuya
rgblight = tinytuya.BulbDevice(cfg['id'], cfg['ip'], cfg['key'])
rgblight.set_version(3.5)
input_scanner = pifacedigitalio.InputEventListener()

def adjust_brightness():
    # Implementation for adjusting brightness will be added when i have the motivation to write it.
    pass

def red_light():
    rgblight.set_colour(255, 0, 0)

def green_light():
    rgblight.set_colour(0, 255, 0)

def blue_light():
    rgblight.set_colour(0, 0, 255)

input_scanner.register(0, pifacedigitalio.IODIR_RISING_EDGE, lambda event: red_light())  # Red
input_scanner.register(1, pifacedigitalio.IODIR_RISING_EDGE, lambda event: green_light())  # Green
input_scanner.register(2, pifacedigitalio.IODIR_RISING_EDGE, lambda event: blue_light())  # Blue
input_scanner.register(3, pifacedigitalio.IODIR_RISING_EDGE, lambda event: adjust_brightness())  # Bright
input_scanner.activate()

try:
    while True:
        time.sleep(1)        
except KeyboardInterrupt:
        input_scanner.deactivate()