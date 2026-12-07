import datetime

from app.errors import (
    NotVaccinatedError,
    OutdatedVaccineError,
    NotWearingMaskError
)


class Cafe:
    def __init__(self, name: str) -> None:
        self.name = name

    def visit_cafe(self, visitor: dict) -> str:
        if "vaccine" not in visitor:
            raise NotVaccinatedError("The visitor is not vaccinated.")
        present = datetime.date.today()
        expiration_date = visitor["vaccine"]["expiration_date"]
        if (expiration_date < present):
            raise OutdatedVaccineError("The visitor has an outdated vaccine.")

        if not visitor["wearing_a_mask"]:
            raise NotWearingMaskError("The visitor is not wearing a mask.")

        return f"Welcome to {self.name}"
