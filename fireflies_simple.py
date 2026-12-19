# Fireflies on Hertha
import plasma
import time
import math
import random

# Choose the number of lights and their amber colour.
number_of_stars = 66
red = 75
green = 40
blue = 15

# Hertha's lights expect blue, green, red.
stars = plasma.WS2812(number_of_stars, color_order=plasma.COLOR_ORDER_BGR)
stars.start()

# Give each bead a speed and a starting place on its hoop.
full_turn = 2 * math.pi
periods = []
phases = []

for i in range(number_of_stars):
    periods.append(random.uniform(20, 60))
    phases.append(random.uniform(0, full_turn))

# Start one stopwatch for all the fireflies.
start_time = time.ticks_ms()

while True:
    elapsed = time.ticks_diff(time.ticks_ms(), start_time) / 1000

    for i in range(number_of_stars):
        # Find the bead. The lower it is, the brighter the light.
        angle = full_turn * elapsed / periods[i] + phases[i]
        height = math.cos(angle)
        brightness = 0.75 - 0.25 * height

        # Dim all three colours together.
        r = int(red * brightness)
        g = int(green * brightness)
        b = int(blue * brightness)
        stars.set_rgb(i, r, g, b)

    time.sleep(0.02)
