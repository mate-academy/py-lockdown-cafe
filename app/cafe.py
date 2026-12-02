from datetime import date
from app.errors import *


class Cafe:
    def __init__(self, name: str) -> None:
        self.name = name

    def visit_cafe(self, visitor: dict) -> str | None:
        if not visitor["wearing_a_mask"]:
            raise NotWearingMaskError("Dress your face!")
        elif "vaccine" not in visitor:
                raise NotVaccinatedError("You should vaccinate youself... Now!")
        elif "vaccine" in visitor:
            end = visitor["vaccine"]["expiration_date"]
            now = date.today()
            diff = end - now
            if str(diff)[0] == "-":
                raise OutdatedVaccineError("Your go-outside license is out!")
        else:
            return f"Welcome to {self.name}"


# def check_permission(visitor: dict) -> None:
#     if "vaccine" not in visitor:
#         raise NotVaccinatedError("You should vaccinate youself... Now!")
#     elif "vaccine" in visitor:
#         end = visitor["vaccine"]["expiration_date"]
#         now = date.today()
#         diff = end - now
#         if str(diff)[0] == "-":
#             raise OutdatedVaccineError("Your go-outside license is out!")
#     elif visitor["wearing_a_mask"] is False:
#         raise NotWearingMaskError("Dress your face!")

        # try:
        #     check_permission(visitor)
        # except NotVaccinatedError:
        #     raise
        # except OutdatedVaccineError:
        #     raise
        # except NotWearingMaskError:
        #     raise
        # else:
        #     return f"Welcome to {self.name}"
