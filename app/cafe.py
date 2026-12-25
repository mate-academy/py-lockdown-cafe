from datetime import date
from app.errors import NotVaccinatedError
from app.errors import OutdatedVaccineError
from app.errors import NotWearingMaskError


class Cafe:

    def __init__(self, name: str) -> None:
        self.name = name

    def visit_cafe(self, visitor: dict) -> str:
        today = date.today()
        if "vaccine" not in visitor:
            raise NotVaccinatedError("Укалісь")
        if visitor["vaccine"]["expiration_date"] < today:
            raise OutdatedVaccineError("термін дозки закінчився")
        if visitor["wearing_a_mask"] is False:
            raise NotWearingMaskError("Вдягай маску!")
        return f"Welcome to {self.name}"
