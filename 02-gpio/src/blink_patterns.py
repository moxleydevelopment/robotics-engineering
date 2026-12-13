from signal import pause

from gpiozero import LED


RED_LED_PIN = 25

red_led = LED(RED_LED_PIN)

print("Starting blink pattern.")

red_led.blink(
    on_time=0.25,
    off_time=0.75,
)

try:
    pause()
except KeyboardInterrupt:
    print("\nStopping.")
finally:
    red_led.off()
    red_led.close()