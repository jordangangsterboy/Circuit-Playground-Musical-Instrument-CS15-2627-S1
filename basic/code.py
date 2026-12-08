from adafruit_circuitplayground.express import cpx

while True:
    if cpx.touch_A1:
        print("Touched A1")
        cpx.pixels.fill((255, 0, 0))
        cpx.play_tone(523, 0.2)
        cpx.pixels.fill((0, 0, 0))
    elif cpx.touch_A2:
        print("Touched A2")
        cpx.pixels.fill((255, 128, 0))
        cpx.play_tone(587, 0.2)
        cpx.pixels.fill((0, 0, 0))
    elif cpx.touch_A3:
        print("Touched A3")
        cpx.pixels.fill((255, 255, 0))
        cpx.play_tone(659, 0.2)
        cpx.pixels.fill((0, 0, 0))
    elif cpx.touch_A4:
        print("Touched A4")
        cpx.pixels.fill((0, 255, 0))
        cpx.play_tone(699, 0.2)
        cpx.pixels.fill((0, 0, 0))
    elif cpx.touch_A5:
        print("Touched A5")
        cpx.pixels.fill((0, 0, 255))
        cpx.play_tone(784, 0.2)
        cpx.pixels.fill((0, 0, 0))
    elif cpx.touch_A6:
        print("Touched A6")
        cpx.pixels.fill((75, 0, 130))
        cpx.play_tone(880, 0.2)
        cpx.pixels.fill((0, 0, 0))
    elif cpx.touch_A7:
        print("Touched A7")
        cpx.pixels.fill((160, 32, 240))
        cpx.play_tone(988, 0.2)
        cpx.pixels.fill((0, 0, 0))