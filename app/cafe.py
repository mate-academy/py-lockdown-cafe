from .errors import (NotVaccinatedError,
                     OutdatedVaccineError,
                     NotWearingMaskError)
import datetime


class Cafe:
    def __init__(self, name: str) -> None:
        self.name = name

    def visit_cafe(self, visitor: dict) -> None:
        if visitor.get("vaccine") is None:
            raise NotVaccinatedError("Visitor is not vaccinated")

        elif visitor["vaccine"]["expiration_date"] < datetime.date.today():
            raise OutdatedVaccineError("Vaccine is outdated")

        elif visitor["wearing_a_mask"] is False:
            raise NotWearingMaskError("Visitor is not wearing a mask")

        else:
            return f"Welcome to {self.name}"
