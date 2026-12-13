class VaccineError(Exception):
    """Base exception for vaccine-related validation errors."""


class NotVaccinatedError(VaccineError):
    """Raised when a visitor has no vaccine record."""


class OutdatedVaccineError(VaccineError):
    """Raised when a visitor's vaccine expiration date is in the past."""


class NotWearingMaskError(Exception):
    """Raised when a visitor is not wearing a mask."""
