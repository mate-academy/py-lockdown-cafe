from datetime import date
from app.errors import NotWearingMaskError, OutdatedVaccineError, NotVaccinatedError


class Cafe:
    def __init__(self, name: str) -> None:
        self.name = name

    def visit_cafe(self, visitor: dict) -> str | None:
        if "vaccine" not in visitor:
                raise NotVaccinatedError("You should vaccinate youself... Now!")
        elif "vaccine" in visitor:
            end = visitor["vaccine"]["expiration_date"]
            now = date.today()
            diff = end - now
            if str(diff)[0] == "-":
                raise OutdatedVaccineError("Your go-outside license is out!")
        elif not visitor["wearing_a_mask"]:
            raise NotWearingMaskError("Dress your face!")
        return f"Welcome to {self.name}"
