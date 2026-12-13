from gpiozero import Button


BUTTON_PIN = 21

button = Button(
    BUTTON_PIN,
    pull_up=True,
)


try:
    print("Waiting for button...")

    button.wait_for_press()

    print("Button pressed.")

    button.wait_for_release()

    print("Button released.")

finally:
    button.close()