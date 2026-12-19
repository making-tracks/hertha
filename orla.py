import plasma
import time

number_of_stars = 66

stars = plasma.WS2812(
    number_of_stars,
    color_order=plasma.COLOR_ORDER_BGR
)

stars.start()

rainbow = [
    (75, 0, 0),     # Red
    (75, 22, 0),    # Orange
    (65, 55, 0),    # Yellow
    (0, 65, 0),     # Green
    (0, 8, 75),     # Blue
    (18, 0, 65),    # Indigo
    (55, 0, 65)     # Violet
]

band_width = 3
speed = 0.75

pattern = []

for colour in rainbow:
    pattern.extend([colour] * band_width)

start_time = time.ticks_ms()

while True:

    elapsed = time.ticks_diff(
        time.ticks_ms(), start_time
    ) / 1000

    movement = elapsed / speed

    for i in range(number_of_stars):

        position = (i - movement) % len(pattern)

        lower = int(position)
        upper = (lower + 1) % len(pattern)

        blend = position - lower

        colour1 = pattern[lower]
        colour2 = pattern[upper]

        r = int(colour1[0] * (1 - blend)
                + colour2[0] * blend)

        g = int(colour1[1] * (1 - blend)
                + colour2[1] * blend)

        b = int(colour1[2] * (1 - blend)
                + colour2[2] * blend)

        stars.set_rgb(i, r, g, b)

    time.sleep(0.02)