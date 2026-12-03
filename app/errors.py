class VaccineError(Exception):
    """Problem with vaccine"""
    pass


class NotVaccinatedError(VaccineError):
    """Didn't find a vaccine"""
    pass


class OutdatedVaccineError(VaccineError):
    """Outdated vaccine"""
    pass


class NotWearingMaskError(Exception):
    """Not wearing mask"""
    pass
