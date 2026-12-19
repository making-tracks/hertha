import plasma
import time
import math

number_of_stars = 66

stars = plasma.WS2812(
    number_of_stars,
    color_order=plasma.COLOR_ORDER_BGR
)

stars.start()

royal_blue = (6, 12, 65)
white = (55, 55, 55)

centre_star = 32

# Musical rhythm of Silent Night
rhythm = [
    1.5, 0.5, 1, 3,
    1.5, 0.5, 1, 3,
    2, 1, 3,
    2, 1, 3,
    2, 1, 1.5, 0.5, 1,
    1.5, 0.5, 1, 3,
    2, 1, 1.5, 0.5, 1,
    1.5, 0.5, 1, 3,
    2, 1, 1.5, 0.5, 1,
    3, 3,
    1, 1, 1, 1.5, 0.5, 1,
    6
]

beat_seconds = 1.5
unit = beat_seconds / 3

verse_duration = sum(rhythm) * unit

while True:

    verse_start = time.ticks_ms()

    for note in rhythm:

        note_start = time.ticks_ms()
        duration = note * unit

        while True:

            elapsed = time.ticks_diff(
                time.ticks_ms(), note_start
            ) / 1000

            if elapsed >= duration:
                break

            verse_time = time.ticks_diff(
                time.ticks_ms(), verse_start
            ) / 1000

            # White light travels along the stars
            position = 32.5 * (
                1 - math.cos(
                    2 * math.pi *
                    verse_time / verse_duration
                )
            )

            # Gentle musical emphasis
            pulse = 0.75 + 0.25 * math.sin(
                math.pi * elapsed / duration
            )

            for i in range(number_of_stars):

                distance = i - position

                glow = math.exp(
                    -(distance ** 2) / 80
                ) * pulse

                r = int(royal_blue[0] * (1 - glow)
                        + white[0] * glow)

                g = int(royal_blue[1] * (1 - glow)
                        + white[1] * glow)

                b = int(royal_blue[2] * (1 - glow)
                        + white[2] * glow)

                if i == centre_star:

                    brightness = 0.85 - 0.15 * math.cos(
                        2 * math.pi * verse_time / 8
                    )

                    r = int(white[0] * brightness)
                    g = int(white[1] * brightness)
                    b = int(white[2] * brightness)

                stars.set_rgb(i, r, g, b)

            time.sleep(0.02)