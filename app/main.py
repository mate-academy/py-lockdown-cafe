from app.cafe import Cafe
from app.errors import VaccineError, NotWearingMaskError


def go_to_cafe(friends: list[dict], cafe: Cafe) -> str:
    errors = []
    for friend in friends:
        try:
            cafe.visit_cafe(friend)
        except VaccineError as e:
            errors.append(e)
        except NotWearingMaskError as e:
            errors.append(e)

    if len(errors) == 0:
        return f"Friends can go to {cafe.name}"

    if any(isinstance(error, VaccineError) for error in errors):
        return "All friends should be vaccinated"

    if any(isinstance(error, NotWearingMaskError) for error in errors):
        return (
            f"Friends should buy "
            f"{sum(
                1 for item in errors 
                if isinstance(item, NotWearingMaskError)
            )} "
            f"masks"
        )
