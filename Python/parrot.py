from abc import ABC, abstractmethod
from enum import Enum


class ParrotType(Enum):
    EUROPEAN = 1
    AFRICAN = 2
    NORWEGIAN_BLUE = 3


class Parrot(ABC):
    BASE_SPEED = 12.0
    LOAD_FACTOR = 9.0
    MAX_VOLTAGE_SPEED = 24.0

    def __new__(cls, type_of_parrot=None, number_of_coconuts=0, voltage=0, nailed=False):
        if cls is Parrot:
            if type_of_parrot == ParrotType.EUROPEAN:
                return super().__new__(EuropeanParrot)
            if type_of_parrot == ParrotType.AFRICAN:
                return super().__new__(AfricanParrot)
            if type_of_parrot == ParrotType.NORWEGIAN_BLUE:
                return super().__new__(NorwegianBlueParrot)
            raise ValueError("should be unreachable")
        return super().__new__(cls)

    @abstractmethod
    def speed(self):
        pass

    @abstractmethod
    def cry(self):
        pass


class EuropeanParrot(Parrot):
    def __init__(self, type_of_parrot=ParrotType.EUROPEAN, number_of_coconuts=0, voltage=0, nailed=False):
        pass

    def speed(self):
        return self.BASE_SPEED

    def cry(self):
        return "Sqoork!"


class AfricanParrot(Parrot):
    def __init__(self, type_of_parrot=ParrotType.AFRICAN, number_of_coconuts=0, voltage=0, nailed=False):
        self._number_of_coconuts = number_of_coconuts

    def speed(self):
        return max(0, self.BASE_SPEED - self.LOAD_FACTOR * self._number_of_coconuts)

    def cry(self):
        return "Sqaark!"


class NorwegianBlueParrot(Parrot):
    def __init__(self, type_of_parrot=ParrotType.NORWEGIAN_BLUE, number_of_coconuts=0, voltage=0, nailed=False):
        self._voltage = voltage
        self._nailed = nailed

    def speed(self):
        return 0 if self._nailed else self._base_speed_with_voltage()

    def cry(self):
        return "Bzzzzzz" if self._voltage > 0 else "..."

    def _base_speed_with_voltage(self):
        return min([self.MAX_VOLTAGE_SPEED, self._voltage * self.BASE_SPEED])
