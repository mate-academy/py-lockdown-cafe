from app.cafe import Cafe
from app.errors import NotWearingMaskError, VaccineError


def go_to_cafe(friends: list[dict], cafe: Cafe) -> str:
    has_vaccine_error = False
    mask_to_buy = 0

    for friend in friends:
        try:
            cafe.visit_cafe(friend)
        except VaccineError:
            has_vaccine_error = True
        except NotWearingMaskError:
            mask_to_buy += 1

    if has_vaccine_error:
        return "All friends should be vaccinated"

    if mask_to_buy:
        return f"Friends should buy {mask_to_buy} masks"

    return f"Friends can go to {cafe.name}"
