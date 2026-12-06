from enum import Enum


class ParrotType(Enum):
    EUROPEAN = 1
    AFRICAN = 2
    NORWEGIAN_BLUE = 3


class Parrot:

    def __init__(self, type_of_parrot, number_of_coconuts, voltage, nailed):
        self._type = type_of_parrot
        self._number_of_coconuts = number_of_coconuts
        self._voltage = voltage
        self._nailed = nailed

    def speed(self):
        if self._type == ParrotType.EUROPEAN:
            return self._european_speed()
        if self._type == ParrotType.AFRICAN:
            return self._african_speed()
        if self._type == ParrotType.NORWEGIAN_BLUE:
            return self._norwegian_blue_speed()
        raise ValueError("should be unreachable")

    def cry(self):
        if self._type == ParrotType.EUROPEAN:
            return self._european_cry()
        if self._type == ParrotType.AFRICAN:
            return self._african_cry()
        if self._type == ParrotType.NORWEGIAN_BLUE:
            return self._norwegian_blue_cry()
        raise ValueError("should be unreachable")

    def _european_speed(self):
        return self._base_speed()

    def _african_speed(self):
        return max(0, self._base_speed() - self._load_factor() * self._number_of_coconuts)

    def _norwegian_blue_speed(self):
        return 0 if self._nailed else self._compute_base_speed_for_voltage(self._voltage)

    def _european_cry(self):
        return "Sqoork!"

    def _african_cry(self):
        return "Sqaark!"

    def _norwegian_blue_cry(self):
        return "Bzzzzzz" if self._voltage > 0 else "..."

    def _compute_base_speed_for_voltage(self, voltage):
        return min([24.0, voltage * self._base_speed()])

    def _load_factor(self):
        return 9.0

    def _base_speed(self):
        return 12.0
