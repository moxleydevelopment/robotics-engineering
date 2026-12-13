from time import sleep

from gpiozero import LED


RED_LED_PIN = 25
GREEN_LED_PIN = 17

red_led = LED(RED_LED_PIN)
green_led = LED(GREEN_LED_PIN)


def all_off():
    """Place both indicators in the OFF state."""
    red_led.off()
    green_led.off()


def ready():
    """Indicate normal/ready operation."""
    red_led.off()
    green_led.on()
    print("STATUS: READY")


def alert():
    """Indicate an alert condition."""
    green_led.off()
    red_led.on()
    print("STATUS: ALERT")


def main():
    try:
        all_off()
        sleep(1)

        ready()
        sleep(3)

        alert()
        sleep(3)

        ready()
        sleep(3)

    finally:
        all_off()
        red_led.close()
        green_led.close()


if __name__ == "__main__":
    main()