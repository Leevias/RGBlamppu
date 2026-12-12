import time
import pifacedigitalio
import tinytuya
import json
brightness = 1000 # Default brightness is 1000
color = (255, 0, 255) # Default color is purple 

# Load configuration from config.json
# This is so the secret key is not in the code, but in a separate file that is not uploaded to github.
with open("config.json") as f:
    config = json.load(f)

# init for piface and tuya
rgblight = tinytuya.BulbDevice(config['id'], config['ip'], config['key'])
rgblight.set_version(3.5)
input_listener = pifacedigitalio.InputEventListener()

def adjust_brightness():
    global brightness
    brightness += 100
    if brightness > 1000:
        brightness = 100

    adjust_color()

def adjust_color():
    global brightness
    brightness_scale = brightness / 1000
    rgblight.set_colour(color[0] * brightness_scale, color[1] * brightness_scale, color[2] * brightness_scale)

def set_color(R, G, B):
    global color
    color = (R, G, B)
    adjust_color()

input_listener.register(0, pifacedigitalio.IODIR_RISING_EDGE, lambda event: set_color(255,0,0))  # Red
input_listener.register(1, pifacedigitalio.IODIR_RISING_EDGE, lambda event: set_color(0,255,0))  # Green
input_listener.register(2, pifacedigitalio.IODIR_RISING_EDGE, lambda event: set_color(255,0,255))  # Purple
input_listener.register(3, pifacedigitalio.IODIR_RISING_EDGE, lambda event: adjust_brightness())  # Brightness
input_listener.activate()

try:
    while True:
        time.sleep(1)
except KeyboardInterrupt:
        input_listener.deactivate()