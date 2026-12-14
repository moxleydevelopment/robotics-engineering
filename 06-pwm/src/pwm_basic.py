from time import sleep

from gpiozero import PWMOutputDevice


MOTOR_PWM_PIN = 18
PWM_FREQUENCY = 100


motor_pwm = PWMOutputDevice(
    MOTOR_PWM_PIN,
    frequency=PWM_FREQUENCY,
    initial_value=0.0,
)


try:
    print("PWM: 0%")
    motor_pwm.value = 0.0
    sleep(2)

    print("PWM: 25%")
    motor_pwm.value = 0.25
    sleep(3)

    print("PWM: 0%")
    motor_pwm.value = 0.0

finally:
    motor_pwm.value = 0.0
    motor_pwm.close()