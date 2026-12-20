from app.cafe import Cafe
from app.errors import VaccineError, NotWearingMaskError


def go_to_cafe(friends: list[dict], cafe: "Cafe") -> str:
    mask = []

    for friend in friends:
        try:
            cafe.visit_cafe(friend)
        except VaccineError:
            return "All friends should be vaccinated"
        except NotWearingMaskError:
            mask.append(friend)

    if mask:
        return f"Friends should buy {len(mask)} masks"
    return f"Friends can go to {cafe.name}"
