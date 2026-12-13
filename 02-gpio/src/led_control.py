from time import sleep

from gpiozero import LED


RED_LED_PIN = 25

red_led = LED(RED_LED_PIN)

try:
    print("Red LED ON")
    red_led.on()
    sleep(2)

    print("Red LED OFF")
    red_led.off()
    sleep(2)

    print("Red LED ON")
    red_led.on()
    sleep(2)

    print("Red LED OFF")
    red_led.off()

finally:
    red_led.off()
    red_led.close()