from app.cafe import Cafe

from app.errors import (
    VaccineError,
    NotWearingMaskError
)


def go_to_cafe(friends: list[dict], cafe: Cafe) -> str:
    masks_to_buy = 0
    message = f"Friends can go to {cafe.name}"
    for visitor in friends:
        try:
            cafe.visit_cafe(visitor)
        except NotWearingMaskError:
            masks_to_buy += 1
            message = f"Friends should buy {masks_to_buy} masks"
        except VaccineError:
            return "All friends should be vaccinated"
    return message
