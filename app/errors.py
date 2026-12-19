class VaccineError(Exception):
    """Base error for vaccine-related issues."""


class NotVaccinatedError(VaccineError):
    """Raised when a visitor has no vaccine record."""


class OutdatedVaccineError(VaccineError):
    """Raised when a visitor's vaccine is expired."""


class NotWearingMaskError(Exception):
    """Raised when a visitor is not wearing a mask."""
