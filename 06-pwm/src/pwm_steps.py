from time import sleep

from gpiozero import PWMOutputDevice


MOTOR_PWM_PIN = 18
PWM_FREQUENCY = 100

DUTY_CYCLES = [
    0.00,
    0.10,
    0.25,
    0.50,
    0.75,
    1.00,
]


motor_pwm = PWMOutputDevice(
    MOTOR_PWM_PIN,
    frequency=PWM_FREQUENCY,
    initial_value=0.0,
)


try:
    for duty_cycle in DUTY_CYCLES:
        print(f"PWM: {duty_cycle:.0%}")
        motor_pwm.value = duty_cycle
        sleep(3)

finally:
    motor_pwm.value = 0.0
    motor_pwm.close()