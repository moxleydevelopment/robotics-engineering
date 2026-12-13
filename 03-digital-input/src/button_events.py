from datetime import datetime
from signal import pause

from gpiozero import Button


BUTTON_PIN = 21

button = Button(
    BUTTON_PIN,
    pull_up=True,
)


def timestamp():
    return datetime.now().isoformat(timespec="milliseconds")


def handle_pressed():
    print(f"{timestamp()} BUTTON PRESSED")


def handle_released():
    print(f"{timestamp()} BUTTON RELEASED")


button.when_pressed = handle_pressed
button.when_released = handle_released


try:
    print("Monitoring button events. Press Ctrl+C to stop.")
    pause()

except KeyboardInterrupt:
    print("\nStopping.")

finally:
    button.close()