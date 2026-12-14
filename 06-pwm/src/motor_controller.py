from gpiozero import PWMOutputDevice


class MotorController:
    def __init__(
        self,
        pin: int,
        frequency: float,
    ) -> None:
        self._output = PWMOutputDevice(
            pin,
            frequency=frequency,
            initial_value=0.0,
        )

    def set_power(self, power: float) -> None:
        if not 0.0 <= power <= 1.0:
            raise ValueError(
                "power must be between 0.0 and 1.0"
            )

        self._output.value = power

    def stop(self) -> None:
        self._output.value = 0.0

    def close(self) -> None:
        self.stop()
        self._output.close()