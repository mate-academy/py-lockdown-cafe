import datetime
from typing import Any


from app import errors


class Cafe:
    def __init__(self, name: str) -> None:
        self.name = name

    def visit_cafe(self, visitor: dict[str, Any]) -> str:
        vaccine = visitor.get("vaccine")
        if not isinstance(vaccine, dict):
            raise errors.NotVaccinatedError("Visitor is not vaccinated.")

        expiration_date = vaccine.get("expiration_date")
        if expiration_date is None:
            raise errors.NotVaccinatedError("Visitor is not vaccinated.")

        if isinstance(expiration_date, datetime.datetime):
            expiration_date = expiration_date.date()

        if not isinstance(expiration_date, datetime.date):
            raise TypeError(
                "expiration_date must be a datetime.date instance."
            )

        if expiration_date < datetime.date.today():
            raise errors.OutdatedVaccineError("Vaccine is outdated.")

        if not visitor.get("wearing_a_mask"):
            raise errors.NotWearingMaskError("Visitor is not wearing a mask.")

        return f"Welcome to {self.name}"
