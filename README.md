# Apollonian Gasket

Circles inside circles, forever. About 2,000 touching circles drawn in pure Python with one math trick.

Part of the **100 Days of Code** series by **Coding with Vishesh** (@codingwithvishesh).

## Tech
turtle + math

## Setup
```bash
pip install pillow numpy imageio imageio-ffmpeg
```

## Run
```bash
python main.py
```

## Video (auto-saved)
When the run finishes, a vertical 1080x1920 (9:16) video named **apollonian_gasket.mp4** is saved in this same folder, ready to upload as an Instagram Reel.
The footer "made with ❤️ codingwithvishesh" is already added at the bottom of the video.
The run takes about 25 seconds. A turtle window opens and you can watch the circles appear.

## How it works
Start with a big circle and three circles inside it. Descartes' circle theorem tells you exactly where the next circle that touches three others must be, then the next, and the next. Python repeats this for about 2,000 circles, and the turtle draws them from the biggest to the smallest.

## Settings (top of main.py)
- `SMALLEST`: smallest circle that is drawn (smaller number = more circles, but slower)
- `SIZE`: size of the picture, `STEP`: circles drawn before the screen refreshes
- `neon()`: how the colors are chosen (by size and by position)
- `recorder.start(...)`: `every` = video speed, `zoom` = size of the picture

## Follow
Instagram: @codingwithvishesh
