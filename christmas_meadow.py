import plasma
import time
import math
import random

number_of_stars = 66

stars = plasma.WS2812(
    number_of_stars,
    color_order=plasma.COLOR_ORDER_BGR
)

stars.start()

evergreen = (2, 45, 12)
antique_gold = (75, 35, 4)
cranberry = (65, 3, 12)
candlelight = (65, 48, 28)
hertha_gold = (75, 40, 15)

palette = [
    evergreen,
    antique_gold,
    cranberry,
    candlelight,
    hertha_gold
]

speed = 15
band_width = 10

phases = []
periods = []

for i in range(number_of_stars):
    phases.append(random.uniform(0, 2 * math.pi))
    periods.append(random.uniform(20, 40))

start_time = time.ticks_ms()

while True:

    elapsed = time.ticks_diff(
        time.ticks_ms(), start_time
    ) / 1000

    for i in range(number_of_stars):

        position = (
            i / band_width - elapsed / speed
        ) % len(palette)

        lower = int(position)
        upper = (lower + 1) % len(palette)

        blend = position - lower

        # Soften the colour transitions
        blend = blend * blend * (3 - 2 * blend)

        colour1 = palette[lower]
        colour2 = palette[upper]

        # Independent gentle shimmer
        brightness = 0.90 + 0.10 * math.cos(
            2 * math.pi * elapsed / periods[i]
            + phases[i]
        )

        r = int((colour1[0] * (1 - blend)
                 + colour2[0] * blend) * brightness)

        g = int((colour1[1] * (1 - blend)
                 + colour2[1] * blend) * brightness)

        b = int((colour1[2] * (1 - blend)
                 + colour2[2] * blend) * brightness)

        stars.set_rgb(i, r, g, b)

    time.sleep(0.02)