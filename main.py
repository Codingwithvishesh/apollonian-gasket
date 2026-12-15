import colorsys
import math
import turtle

import recorder

# ------------------------------------------------------------ settings
SIZE = 330                       # radius of the big outer circle, in turtle units
SMALLEST = 0.9                   # circles smaller than this (in turtle units) are not drawn
STEP = 6                         # circles drawn before the screen refreshes (smaller = slower)
BG = "#05030f"

screen = turtle.Screen()
screen.setup(720, 720)
screen.bgcolor(BG)
screen.title("Apollonian Gasket")
screen.tracer(0)

pen = turtle.Turtle(visible=False)
pen.speed(0)
pen.penup()

recorder.start("apollonian_gasket", every=1, zoom=1.5)


# ------------------------------------------------------------ circles inside circles (Descartes' theorem)
# a circle is (curvature k, centre z) ; the outer circle has a negative curvature
outer = (-1.0, 0j)
a, b = (2.0, -0.5 + 0j), (2.0, 0.5 + 0j)
c = (3.0, 2j / 3)
d = (3.0, -2j / 3)


def fourth(c1, c2, c3, old):
    """The other circle that touches c1, c2 and c3 (old is the one we already have)."""
    k = 2 * (c1[0] + c2[0] + c3[0]) - old[0]
    z = (2 * (c1[0] * c1[1] + c2[0] * c2[1] + c3[0] * c3[1]) - old[0] * old[1]) / k
    return (k, z)


circles = [outer, a, b, c, d]
queue = [(outer, a, b, c), (outer, a, c, b), (outer, b, c, a), (a, b, c, outer),
         (outer, a, b, d), (outer, a, d, b), (outer, b, d, a), (a, b, d, outer)]
limit = 1 / (SMALLEST / SIZE)
while queue:
    c1, c2, c3, old = queue.pop()
    new = fourth(c1, c2, c3, old)
    if abs(new[0]) > limit:
        continue
    circles.append(new)
    queue += [(c1, c2, new, c3), (c1, c3, new, c2), (c2, c3, new, c1)]

# big circles first; circles of the same size are drawn in a sweep around the picture
circles.sort(key=lambda circle: (round(math.log(abs(circle[0])) * 3), math.atan2(circle[1].imag, circle[1].real)))


def neon(k, z, fill):
    """Outline color (fill=False) or fill color (fill=True). The hue depends on the size and on where the circle sits."""
    u = math.log(abs(k)) / math.log(limit)                    # 0 = big circle, 1 = smallest circle
    around = (math.atan2(z.imag, z.real) / (2 * math.pi) + 0.5) if z != 0 else 0
    hue = 0.52 + 0.45 * (0.5 * u ** 0.85 + 0.5 * around)         # cyan -> blue -> violet -> magenta -> pink
    if fill:
        r, g, b = colorsys.hsv_to_rgb(hue, 0.88, 0.50 + 0.50 * u ** 0.8)
    else:
        r, g, b = colorsys.hsv_to_rgb(hue, 0.55, 1.0)
    return "#%02x%02x%02x" % (int(r * 255), int(g * 255), int(b * 255))


# ------------------------------------------------------------ draw them, biggest first
for n, (k, z) in enumerate(circles, 1):
    r = SIZE / abs(k)
    x, y = z.real * SIZE, z.imag * SIZE
    pen.goto(x, y - r)
    pen.setheading(0)
    pen.color(neon(k, z, False), "#080414" if k < 0 else neon(k, z, True))
    pen.width(4 if r > 150 else 3 if r > 40 else 2 if r > 8 else 1)
    pen.begin_fill()
    pen.pendown()
    pen.circle(r)
    pen.end_fill()
    pen.penup()
    if n < 30 or (n < 160 and n % 2 == 0) or n % STEP == 0:        # slow at the start, faster later
        screen.update()
screen.update()

recorder.stop(hold=3)
turtle.done()
