import json
import time
import tinytuya

# datos del bombillo
with open("devices.json") as f:
    disp = json.load(f)[0]

bombillo = tinytuya.BulbDevice(disp["id"], "192.168.1.47", disp["key"])
bombillo.set_version(3.5)
bombillo.set_socketPersistent(True)

# prender
bombillo.turn_on()
time.sleep(2)

# rojo
bombillo.set_colour(255, 0, 0)
bombillo.set_brightness_percentage(100)
time.sleep(2)

# verde
bombillo.set_colour(0, 255, 0)
time.sleep(2)

# blanco
bombillo.set_white_percentage(100, 50)
time.sleep(2)

# apagar
bombillo.turn_off()