from .errors import (NotVaccinatedError,
                     OutdatedVaccineError,
                     NotWearingMaskError,
                     VaccineError)
from .cafe import Cafe


def go_to_cafe(friends: list, cafe: Cafe) -> None | str:
    masks_to_buy = 0
    try:
        for friend in friends:
            try:
                cafe.visit_cafe(friend)
            except NotWearingMaskError:
                masks_to_buy += 1

    except VaccineError:
        return "All friends should be vaccinated"

    if masks_to_buy > 0:
        return f"Friends should buy {masks_to_buy} masks"

    else:
        return f"Friends can go to {cafe.name}"
