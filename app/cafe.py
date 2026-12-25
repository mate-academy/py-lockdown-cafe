import datetime

from app.errors import (
    NotVaccinatedError,
    NotWearingMaskError,
    OutdatedVaccineError
)


class Cafe:
    def __init__(self, name: str) -> None:
        self.name = name

    def visit_cafe(self, visitor: dict) -> str:
        visitor_name = visitor.get("name")
        vaccine = visitor.get("vaccine")

        if not vaccine:
            raise NotVaccinatedError(f"{visitor_name} is not vaccinated.")
        if vaccine["expiration_date"] < datetime.date.today():
            raise OutdatedVaccineError(
                f"{visitor_name}'s vaccine has expired."
            )
        if not visitor.get("wearing_a_mask"):
            raise NotWearingMaskError(f"{visitor_name} is not wearing a mask.")

        return f"Welcome to {self.name}"
