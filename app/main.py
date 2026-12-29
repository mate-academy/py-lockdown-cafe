from app.cafe import Cafe
from app.errors import NotWearingMaskError, VaccineError


def go_to_cafe(friends: list[dict], cafe: Cafe) -> str:
    count_musk_buy = 0

    for friend in friends:
        try:
            cafe.visit_cafe(friend)
        except NotWearingMaskError:
            count_musk_buy += 1
        except VaccineError:
            return "All friends should be vaccinated"
    if count_musk_buy > 0:
        return f"Friends should buy {count_musk_buy} masks"
    return f"Friends can go to {cafe.name}"
