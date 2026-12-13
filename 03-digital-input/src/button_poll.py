from time import sleep

from gpiozero import Button


BUTTON_PIN = 21

button = Button(
    BUTTON_PIN,
    pull_up=True,
)


try:
    while True:
        if button.is_pressed:
            print("PRESSED")
        else:
            print("RELEASED")

        sleep(0.1)

except KeyboardInterrupt:
    print("\nStopping.")

finally:
    button.close()