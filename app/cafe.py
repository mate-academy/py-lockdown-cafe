import datetime
from app.errors import (
    NotVaccinatedError,
    OutdatedVaccineError,
    NotWearingMaskError,
)


class Cafe:
    def __init__(self, name: str) -> None:
        self.name = name

    def visit_cafe(self, visitor: dict) -> str:
        if "vaccine" not in visitor:
            raise NotVaccinatedError("Visitor is not vaccinated.")

        today_date = datetime.date.today()
        expiration_date = visitor["vaccine"]["expiration_date"]
        if expiration_date < today_date:
            raise OutdatedVaccineError("Visitor vaccine is out of date.")

        mask_wear = visitor["wearing_a_mask"]
        if not mask_wear:
            raise NotWearingMaskError("Visitor is not wearing mask.")

        return f"Welcome to {self.name}"
