class VaccineError(Exception):
    """Raised when a visitor fails a vaccination requirement."""


class NotVaccinatedError(VaccineError):
    """Raised when a visitor has no vaccine record."""


class OutdatedVaccineError(VaccineError):
    """Raised when a visitor's vaccine has expired."""


class NotWearingMaskError(Exception):
    """Raised when a visitor is not wearing a mask."""
