from time import sleep

from gpiozero import OutputDevice


MOTOR_CONTROL_PIN = 18

motor_switch = OutputDevice(
    MOTOR_CONTROL_PIN,
    active_high=True,
    initial_value=False,
)


try:
    print("MOTOR: OFF")
    motor_switch.off()
    sleep(1)

    print("MOTOR: ON")
    motor_switch.on()
    sleep(1)

    print("MOTOR: OFF")
    motor_switch.off()
    sleep(1)
    
    print("MOTOR: ON")
    motor_switch.on()
    sleep(1)

    print("MOTOR: OFF")
    motor_switch.off()

finally:
    motor_switch.off()
    motor_switch.close()