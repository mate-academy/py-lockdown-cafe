import datetime

from app.errors import (
    NotVaccinatedError,
    NotWearingMaskError,
    OutdatedVaccineError
)


class Cafe:
    def __init__(self, name: str) -> None:
        self.name = name

    def visit_cafe(self, visitor: dict) -> None:
        name = visitor.get("name", "Unknown")
        vaccien = visitor.get("vaccine")
        if vaccien is None:
            raise NotVaccinatedError(
                f"Visitor '{name}' is not vaccinated."
            )
        expiriance_date = vaccien.get("expiration_date")
        if expiriance_date is None or expiriance_date < datetime.date.today():
            raise OutdatedVaccineError(
                f"Visitor '{name}' has an outdated vaccine."
            )
        if not visitor.get("wearing_a_mask", False):
            raise NotWearingMaskError(
                f"Visitor '{name}' is not wearing a mask."
            )
        return f"Welcome to {self.name}"
