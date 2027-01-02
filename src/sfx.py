import winsound
import time


# Play the sound for quest completion.
def play_completion_sound() -> None:
    winsound.Beep(523, 150)
    winsound.Beep(659, 150)
    winsound.Beep(784, 150)
    winsound.Beep(1047, 400)
    time.sleep(1)
    winsound.Beep(1047, 400)
    winsound.Beep(784, 150)
    winsound.Beep(659, 150)
    winsound.Beep(523, 150)

# Play the sound for quest abandonment.
def play_abandon_sound() -> None:
    winsound.Beep(523, 150)
    winsound.Beep(440, 150)
    winsound.Beep(392, 150)
    time.sleep(0.5)
    winsound.Beep(392, 150)
    winsound.Beep(440, 150)
    winsound.Beep(523, 150)
