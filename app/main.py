from app.errors import (
    VaccineError,
    NotWearingMaskError
)
from app.cafe import Cafe


def go_to_cafe(friends: list[dict], cafe: Cafe) -> str:
    nr_of_masks_to_buy = 0
    for friend in friends:
        try:
            cafe.visit_cafe(friend)
        except VaccineError:
            return "All friends should be vaccinated"
        except NotWearingMaskError:
            nr_of_masks_to_buy += 1
    if nr_of_masks_to_buy:
        return f"Friends should buy {nr_of_masks_to_buy} masks"
    return f"Friends can go to {cafe.name}"
