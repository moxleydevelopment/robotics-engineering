from time import sleep

from gpiozero import PWMOutputDevice


MOTOR_PWM_PIN = 18
PWM_FREQUENCY = 100

STEP = 0.10
STEP_DELAY = 0.5


motor_pwm = PWMOutputDevice(
    MOTOR_PWM_PIN,
    frequency=PWM_FREQUENCY,
    initial_value=0.0,
)


def set_motor_power(value: float) -> None:
    if not 0.0 <= value <= 1.0:
        raise ValueError("Motor power must be between 0.0 and 1.0")

    motor_pwm.value = value
    print(f"PWM command: {value:.0%}")


try:
    for step in range(0, 11):
        set_motor_power(step * STEP)
        sleep(STEP_DELAY)

    for step in range(9, -1, -1):
        set_motor_power(step * STEP)
        sleep(STEP_DELAY)

finally:
    motor_pwm.value = 0.0
    motor_pwm.close()