from datetime import datetime
from pathlib import Path
from signal import pause

from gpiozero import Button, LED


TILT_PIN = 4
GREEN_LED_PIN = 25
RED_LED_PIN = 17

LOG_FILE = Path("data/events.log")

tilt = Button(
    TILT_PIN,
    pull_up=True,
    bounce_time=0.05,
)

green_led = LED(GREEN_LED_PIN)
red_led = LED(RED_LED_PIN)


def timestamp():
    return datetime.now().isoformat(timespec="milliseconds")


def write_event(state):
    message = f"{timestamp()} {state}"

    print(message)

    with LOG_FILE.open("a", encoding="utf-8") as log_file:
        log_file.write(message + "\n")


def ready():
    red_led.off()
    green_led.on()
    write_event("READY")


def tilted():
    green_led.off()
    red_led.on()
    write_event("TILT")


def all_off():
    green_led.off()
    red_led.off()


tilt.when_pressed = tilted
tilt.when_released = ready


try:
    all_off()

    if tilt.is_pressed:
        tilted()
    else:
        ready()

    print("Monitoring tilt sensor. Press Ctrl+C to stop.")

    pause()

except KeyboardInterrupt:
    print("\nStopping.")

finally:
    all_off()
    tilt.close()
    green_led.close()
    red_led.close()