# Fireflies | Hertha
# MicroPython with Pimoroni's plasma module
#
# I wanted a string of little amber lights, each glowing and fading
# at its own pace. I picture 66 embroidery hoops, each with a red bead
# travelling clockwise around the rim. The lower the bead, the brighter
# its firefly glows.

# 1. Gather the tools
import plasma  # Control the LEDs.
import time    # Read the stopwatch and pause between updates.
import math    # Use pi and cosine to turn a circle into a gentle pulse.
import random  # Give each firefly its own rhythm and starting position.

# 2. Set up the lights
# Change this number to match the number of LEDs on your string.
# Both loops below use it, so we only need to set it once.
number_of_stars = 66

# When I first asked Hertha for red, I got blue! Her LEDs expect
# blue, green and red (BGR), in that order. Plasma rearranges the
# values for us, so we can still write red, green, blue in set_rgb().
# For a different string, test red, green and blue one at a time
# and adjust color_order here if the colours come out wrong.
stars = plasma.WS2812(
    number_of_stars,
    color_order=plasma.COLOR_ORDER_BGR
)

# Start sending colour data to the LEDs.
stars.start()

# 3. Mix the amber colour
# Each channel takes a whole number from 0 to 255.
# These are the values at the brightest point of a firefly's glow.
# Change their proportions to mix a different colour.
red = 75
green = 40
blue = 15

# 4. Give each firefly its own little plan
# Start with two empty lists. The same index in both lists belongs
# to the same firefly. For example, periods[3] and phases[3] tell us
# how fast bead 3 moves and where it starts.
periods = []
phases = []

# This loop runs once for each light. With 66 lights, i goes from 0 to 65.
# We make these random choices just once, before the display begins.
for i in range(number_of_stars):
    # Period = seconds for one complete trip around the hoop.
    # For a livelier display, try 3 and 10 instead of 20 and 60.
    periods.append(random.uniform(20, 60))

    # Phase = where the bead starts. Imagine laying pieces of wool,
    # each as long as the radius, around the rim. It takes about 6.28
    # pieces to go all the way round. That's 2 * pi radians.
    # Pick a starting angle anywhere around that circle.
    phases.append(random.uniform(0, 2 * math.pi))

# 5. Take one starting reading from Hertha's stopwatch
# All the fireflies share this reading. If we took it again inside
# the loop, the elapsed time would keep going back to almost zero.
start_time = time.ticks_ms()

# 6. Keep the display running
while True:

    # Read the stopwatch once per round so every firefly gets the
    # same elapsed time. ticks_diff finds the gap in milliseconds.
    # Divide by 1,000 to get seconds, the units we used for periods.
    elapsed = time.ticks_diff(
        time.ticks_ms(), start_time
    ) / 1000

    # Visit each firefly in turn, using its own period and phase.
    for i in range(number_of_stars):

        # 7. Find the bead on its hoop
        # elapsed / periods[i] gives the number of turns travelled.
        # Multiply by 2 * pi to express those turns in radians.
        # Add phases[i] to account for where this bead started.
        # For example, 15 seconds into a 60-second cycle is a quarter
        # turn. A bead that started at 3 o'clock has reached 6 o'clock.
        #
        # 8. Turn the bead's height into brightness
        # Measuring clockwise from 12, cosine gives the bead's height
        # on a hoop of radius 1. The bead moves steadily round the rim,
        # but its height changes slowly near the top and bottom.
        # That's why the light seems to linger at each end of its glow.
        #
        # 0.75 is the centre of the brightness range (75%).
        # 0.25 is the radius, or amplitude (25 percentage points).
        # The minus sign makes the light brightest at the bottom.
        #   12 o'clock   cosine =  1    50%   dimmest
        #    3 o'clock   cosine =  0    75%   brightening
        #    6 o'clock   cosine = -1   100%   brightest
        #    9 o'clock   cosine =  0    75%   dimming
        # For a gentler pulse from 60% to 80%, try 0.70 and 0.10.
        brightness = 0.75 - 0.25 * math.cos(
            2 * math.pi * elapsed / periods[i]
            + phases[i]
        )

        # 9. Set the colour of firefly i
        # Imagine three linked dimmer switches. We scale all three
        # channels together to keep the amber mix as the light fades.
        # int() drops the fractional part to give whole numbers.
        # At half brightness, (75, 40, 15) becomes (37, 20, 7).
        stars.set_rgb(
            i,
            int(red * brightness),
            int(green * brightness),
            int(blue * brightness)
        )

    # 10. Rest for 20 milliseconds after visiting ALL the fireflies.
    # Notice the indentation. One level further in and Hertha would
    # take 66 little rests per round, making the movement jerky.
    time.sleep(0.02)
