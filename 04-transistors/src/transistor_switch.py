from time import sleep

from gpiozero import OutputDevice


TRANSISTOR_PIN = 18

transistor = OutputDevice(
    TRANSISTOR_PIN,
    active_high=True,
    initial_value=False,
)


try:
    print("TRANSISTOR: OFF")
    transistor.off()
    sleep(2)

    print("TRANSISTOR: ON")
    transistor.on()
    sleep(2)

    print("TRANSISTOR: OFF")
    transistor.off()

finally:
    transistor.off()
    transistor.close()