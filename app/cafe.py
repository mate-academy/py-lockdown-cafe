import datetime

from app.errors import (
    NotVaccinatedError,
    OutdatedVaccineError,
    NotWearingMaskError,
)


class Cafe:
    def __init__(
        self,
        name: str,
    ) -> None:
        self.name = name

    def visit_cafe(
        self,
        visitor: dict,
    ) -> str:
        try:
            exp_date = visitor["vaccine"]["expiration_date"]

        except KeyError:
            raise NotVaccinatedError(
                f'{visitor["name"]} is not vaccinated.'
            )

        if exp_date < datetime.date.today():
            raise OutdatedVaccineError(
                f'{visitor["name"]}\'s vaccine has expired.'
            )

        if visitor["wearing_a_mask"] is False:
            raise NotWearingMaskError(
                f'{visitor["name"]} doesn\'t have a mask'
            )

        return f"Welcome to {self.name}"
