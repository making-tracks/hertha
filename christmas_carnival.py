import plasma
import time

number_of_stars = 66

stars = plasma.WS2812(
    number_of_stars,
    color_order=plasma.COLOR_ORDER_BGR
)

stars.start()

red = (75, 0, 0)
blue = (0, 0, 75)
green = (0, 75, 0)

pattern = [red] * 3 + [blue] * 3 + [green] * 3

speed = 0.75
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