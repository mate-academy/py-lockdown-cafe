from app import cafe
from app.errors import VaccineError, NotWearingMaskError


def go_to_cafe(friends: list[dict], cafe: cafe.Cafe) -> str:
    """
    Takes a list of friends and a cafe,
    and returns if they can go to cafe
    """
    not_wearing_mask_counter = 0

    for friend in friends:
        try:
            cafe.visit_cafe(friend)
        except VaccineError:
            return "All friends should be vaccinated"
        except NotWearingMaskError:
            not_wearing_mask_counter += 1

    if not_wearing_mask_counter:
        return f"Friends should buy {not_wearing_mask_counter} masks"

    return f"Friends can go to {cafe.name}"
