import datetime
from typing import Any

from app.errors import (
    NotVaccinatedError,
    NotWearingMaskError,
    OutdatedVaccineError,
)


class Cafe:
    def __init__(self, name: str) -> None:
        self.name = name

    def visit_cafe(self, visitor: dict[str, Any]) -> str:
        visitor_name = visitor.get("name", "Visitor")

        if "vaccine" not in visitor:
            raise NotVaccinatedError(
                f"{visitor_name} cannot visit without a vaccine."
            )

        expiration_date = visitor["vaccine"]["expiration_date"]
        if expiration_date < datetime.date.today():
            raise OutdatedVaccineError(
                f"{visitor_name}'s vaccine has expired."
            )

        if not visitor.get("wearing_a_mask", False):
            raise NotWearingMaskError(
                f"{visitor_name} cannot visit without wearing a mask."
            )

        return f"Welcome to {self.name}"
