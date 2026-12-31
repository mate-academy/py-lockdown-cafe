import datetime
from app.errors import (NotVaccinatedError,
                        OutdatedVaccineError,
                        NotWearingMaskError)
from typing import Any


class Cafe:
    def __init__(self, name: str) -> None:
        self.name = name

    def visit_cafe(self, visitor: dict) -> Any:

        if "vaccine" not in visitor:
            raise NotVaccinatedError

        if visitor["vaccine"]["expiration_date"] < datetime.date.today():
            raise OutdatedVaccineError

        if ("wearing_a_mask" not in visitor
                or visitor["wearing_a_mask"] is False):
            raise NotWearingMaskError

        if ("vaccine" in visitor
                and visitor["vaccine"]["expiration_date"]
                >= datetime.date.today()
                and visitor["wearing_a_mask"] is True):
            return f"Welcome to {self.name}"
