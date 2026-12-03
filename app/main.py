from app.errors import NotVaccinatedError, NotWearingMaskError, OutdatedVaccineError
from app.cafe import Cafe
from datetime import date


def go_to_cafe(friends: list, cafe: Cafe) -> str:
    masks_to_buy = 0
    vaccine_problems = False
    for friend in friends:
        try:
            cafe.visit_cafe(friend)
        except (NotVaccinatedError, OutdatedVaccineError):
            vaccine_problems = True
        except NotWearingMaskError:
            masks_to_buy += 1
        else:
            continue
    if masks_to_buy > 0:
        return f"Friends should buy {masks_to_buy} masks"
    elif vaccine_problems is True:
        return "All friends should be vaccinated"
    return f"Friends can go to {cafe.name}"
