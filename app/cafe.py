import datetime

from app.errors import (
    NotVaccinatedError,
    NotWearingMaskError,
    OutdatedVaccineError,
)


class Cafe:
    def __init__(self, name: str) -> None:
        self.name = name

    def visit_cafe(self, visitor: dict) -> str:
        visitor_name = visitor.get("name", "Visitor")
        if "vaccine" not in visitor:
            raise NotVaccinatedError(
                f"{visitor_name} is not vaccinated "
                f"and cannot visit {self.name}."
            )
        if visitor["vaccine"]["expiration_date"] < datetime.date.today():
            raise OutdatedVaccineError(
                f"The vaccine of {visitor_name} has expired."
            )
        if not visitor.get("wearing_a_mask"):
            raise NotWearingMaskError(
                f"{visitor_name} must wear a mask to visit {self.name}."
            )
        return f"Welcome to {self.name}"
