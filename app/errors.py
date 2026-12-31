from abc import ABC


class VaccineError(Exception, ABC):
    pass


class NotVaccinatedError(VaccineError):
    def __str__(self) -> str:
        return "Not vaccinated"


class OutdatedVaccineError(VaccineError):
    def __str__(self) -> str:
        return "Outdated"


class NotWearingMaskError(Exception):
    def __str__(self) -> str:
        return "Not wearing mask"
