from abc import ABC


class VaccineError(Exception, ABC):
    pass

class NotVaccinatedError(VaccineError):
    def __str__(self):
        return "Not vaccinated"

class OutdatedVaccineError(VaccineError):
    def __str__(self):
        return "Outdated"

class NotWearingMaskError(Exception):
    def __str__(self):
        return "Not wearing mask"