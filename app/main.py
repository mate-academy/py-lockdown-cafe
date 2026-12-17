# write your code here
from app.errors import VaccineError, NotWearingMaskError
from app.cafe import Cafe


def go_to_cafe(friends: list[dict], cafe: Cafe) -> str:
    has_mask_problem = False

    for friend in friends:
        try:
            cafe.visit_cafe(friend)

        except VaccineError:
            return "All friends should be vaccinated"

        except NotWearingMaskError:
            has_mask_problem = True

    if has_mask_problem:
        masks_to_buy = sum(
            not friend["wearing_a_mask"]
            for friend in friends
        )

        return f"Friends should buy {masks_to_buy} masks"

    return f"Friends can go to {cafe.name}"
