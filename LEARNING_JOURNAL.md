# Hertha | Learning journal

## 19 December 2026 · Fireflies

I had a perfectly good working programme and could have left it at that. I love watching my fireflies. But I’d had quite a lot of help writing the [code](fireflies.py) and I wanted to know how I’d made them move.

By the end of the afternoon I had a picture in my head of 66 embroidery hoops, each with a little red bead travelling round it. Somewhere along the way a steam locomotive got involved.

### When red came out blue

One of the first things we discovered when we got the lights was that asking for red gave us blue. I remembered that today when we got to this line.

```python
color_order=plasma.COLOR_ORDER_BGR
```

Hertha’s lights expect their colour information in the order blue, green, red. Once we’d told Plasma that, I could carry on mixing my colours in the familiar order of red, green, blue.

A note for anyone trying this with their own lights. It’s worth asking for red, green and blue separately before spending ages trying to get just the right shade of amber.

### A piece of wool and a little trigonometry

I wish my maths teacher had explained radians to me with a piece of wool.

Imagine cutting a length of wool from the centre of an embroidery hoop to its edge. Now lay it along the rim. Draw a line from each end of the wool back to the centre. The angle between those lines is one radian.

It takes just over six of those lengths of wool to get all the way round. Suddenly `2 * math.pi` meant something I could picture.

Then we put a red bead on the hoop and stood the hoop upright. Imagine the bead travelling clockwise at a steady speed. Watch what happens to its height.

At 12 o’clock the bead is moving sideways. At 3 o’clock it’s heading straight down. Its speed around the hoop hasn’t changed at all, yet its height is now changing as quickly as it can.

That was the moment I interrupted the lesson.

> before we move on. I have a picture of a piston in a wheel in my head. why?

I could see the wheel turning and the piston moving backwards and forwards. I’d recognised the connection between going round in a circle and moving to and fro. A real connecting rod complicates the maths a little, but that was the picture that made it click for me.

### Why the light lingers

In Fireflies we measure the angle clockwise from the top. Cosine tells us how high the bead is relative to the centre, in units of the radius. We’ve arranged things so that the lower the bead, the brighter the light.

| Where’s the bead? | What’s the firefly doing? |
| --- | --- |
| 12 o’clock | Dimmest at 50% |
| 3 o’clock | Brightening through 75% |
| 6 o’clock | Brightest at 100% |
| 9 o’clock | Dimming through 75% |

What delights me is that we didn’t have to tell the light to linger at its brightest and dimmest. That gentle slowing down comes from the way the bead’s height changes as it goes round the hoop.

### Each firefly has its own little plan

I’d assumed there was a lot of randomness going on while I watched Hertha. In fact, the programme makes just two random choices for each firefly when it starts.

- **Period** is how long the bead takes to go round once, somewhere between 20 and 60 seconds.
- **Phase** is where on the hoop the bead starts.

The two lists work like two columns in a dataset. The index tells me which firefly I’m looking at. So `periods[3]` and `phases[3]` both belong to the fourth firefly. I’m still getting used to counting from zero.

All 66 share a stopwatch. Each time round the display loop, Hertha reads it once and works out where every bead has got to.

### The bit I found difficult

I struggled to work out a quarter of 56 seconds in my head. But I knew 56 seconds was nearly a minute, so a quarter of a turn had to take just under 15 seconds.

Then I could see it. A minute has four quarters and I had four seconds too many. Take one second off each quarter and I’m left with 14 seconds.

I found amplitude tricky too. I thought making the second number smaller would give me a greater range of brightness.

```python
brightness = 0.75 - 0.25 * math.cos(
    2 * math.pi * elapsed / periods[i]
    + phases[i]
)
```

What helped was imagining a tape measure alongside the hoop. The first number marks the centre at 75%. The second gives me the radius of 25 percentage points. A smaller hoop reaches less far in either direction.

If I want to change the effect, I can choose the dimmest and brightest settings first and let Python do the arithmetic.

```python
minimum = 0.60
maximum = 0.80

centre = (maximum + minimum) / 2
amplitude = (maximum - minimum) / 2
```

That gives me a centre of 70% and an amplitude of 10 percentage points. I might try that one evening to see whether I prefer the gentler pulse.

### Four little spaces

The last line of the programme is `time.sleep(0.02)`. I was asked what would happen if I moved it four spaces further in, so it sat inside the loop that visits each light.

> Hertha would get more rest.

She certainly would. One little rest after every firefly adds up to 1.32 seconds per round. At the moment she has just one 20-millisecond rest after visiting all 66.

I think what I’ll remember most about today is how much easier it was to read that long line of Python once I could picture something moving. Next time I get stuck with a piece of maths, I shall ask myself what I could make with a bit of wool.
