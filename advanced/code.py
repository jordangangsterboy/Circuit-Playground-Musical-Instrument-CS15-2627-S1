from adafruit_circuitplayground.express import cpx

recording = False
recorded_notes = []

notes = {
    "C": (523, (255, 0, 0)),
    "D": (587, (255, 128, 0)),
    "E": (659, (255, 255, 0)),
    "F": (699, (0, 255, 0)),
    "G": (784, (0, 0, 255)),
    "A": (880, (75, 0, 130)),
    "B": (988, (160, 32, 240)),
}

while True:
    try:
        if cpx.button_a:
            if not recording:
                recording = True
                recorded_notes = []
                cpx.red_led = True
            else:
                recording = False
                cpx.red_led = False
            while cpx.button_a:
                pass

        elif cpx.button_b and not recording and len(recorded_notes) > 0:
            while cpx.button_b:
                pass
            for note in recorded_notes:
                if note in notes:
                    freq, color = notes[note]
                    cpx.pixels[0] = (0, 255, 0)
                    for i in range(1, 10):
                        cpx.pixels[i] = color
                    cpx.play_tone(freq, 0.2)
                    cpx.stop_tone()
                    for i in range(1, 10):
                        cpx.pixels[i] = (0, 0, 0)
            cpx.pixels.fill((0, 0, 0))

        elif cpx.touch_A1:
            print("Touched A1")
            freq, color = notes["C"]
            cpx.pixels.fill(color)
            cpx.play_tone(freq, 0.2)
            cpx.pixels.fill((0, 0, 0))
            if recording:
                recorded_notes.append("C")
        elif cpx.touch_A2:
            print("Touched A2")
            freq, color = notes["D"]
            cpx.pixels.fill(color)
            cpx.play_tone(freq, 0.2)
            cpx.pixels.fill((0, 0, 0))
            if recording:
                recorded_notes.append("D")
        elif cpx.touch_A3:
            print("Touched A3")
            freq, color = notes["E"]
            cpx.pixels.fill(color)
            cpx.play_tone(freq, 0.2)
            cpx.pixels.fill((0, 0, 0))
            if recording:
                recorded_notes.append("E")
        elif cpx.touch_A4:
            print("Touched A4")
            freq, color = notes["F"]
            cpx.pixels.fill(color)
            cpx.play_tone(freq, 0.2)
            cpx.pixels.fill((0, 0, 0))
            if recording:
                recorded_notes.append("F")
        elif cpx.touch_A5:
            print("Touched A5")
            freq, color = notes["G"]
            cpx.pixels.fill(color)
            cpx.play_tone(freq, 0.2)
            cpx.pixels.fill((0, 0, 0))
            if recording:
                recorded_notes.append("G")
        elif cpx.touch_A6:
            print("Touched A6")
            freq, color = notes["A"]
            cpx.pixels.fill(color)
            cpx.play_tone(freq, 0.2)
            cpx.pixels.fill((0, 0, 0))
            if recording:
                recorded_notes.append("A")
        elif cpx.touch_A7:
            print("Touched A7")
            freq, color = notes["B"]
            cpx.pixels.fill(color)
            cpx.play_tone(freq, 0.2)
            cpx.pixels.fill((0, 0, 0))
            if recording:
                recorded_notes.append("B")
    except Exception as e:
        print("Error:", e)
        cpx.stop_tone()
        cpx.pixels.fill((0, 0, 0))