import plasma
import time
import math

number_of_stars = 66

stars = plasma.WS2812(
    number_of_stars,
    color_order=plasma.COLOR_ORDER_BGR
)

stars.start()

red = 75
green = 40
blue = 15

period = 15
start_time = time.ticks_ms()

while True:

    elapsed = time.ticks_diff(
        time.ticks_ms(), start_time
    ) / 1000

    brightness = 0.75 - 0.25 * math.cos(
        2 * math.pi * elapsed / period
    )

    for i in range(number_of_stars):
        stars.set_rgb(
            i,
            int(red * brightness),
            int(green * brightness),
            int(blue * brightness)
        )

    time.sleep(0.02)