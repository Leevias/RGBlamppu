import time
import pifacedigitalio
import tinytuya

rgblight = tinytuya.BulbDevice('lights device id', 'lights ip adress', 'LOCAL_KEY(difficult to find)')
rgblight.set_version(3.5)
input_scanner = pifacedigitalio.InputEventListener()
run = True

def adjust_brightness():
    # Implementation for adjusting brightness coming if i get this working.
    pass

def red_light():
    rgblight.set_colour(255, 0, 0)

def green_light():
    rgblight.set_colour(0, 255, 0)

def blue_light():
    rgblight.set_colour(0, 0, 255)

input_scanner.register(0, pifacedigitalio.IODIR_FALLING_EDGE, lambda event: red_light())  # Red
input_scanner.register(1, pifacedigitalio.IODIR_FALLING_EDGE, lambda event: green_light())  # Green
input_scanner.register(2, pifacedigitalio.IODIR_FALLING_EDGE, lambda event: blue_light())  # Blue
input_scanner.register(3, pifacedigitalio.IODIR_FALLING_EDGE, lambda event: adjust_brightness())  # Bright
input_scanner.activate()

try:
    while run:
        time.sleep(1)        
except KeyboardInterrupt:
        run = False
        input_scanner.deactivate()