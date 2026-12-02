from app.errors import *
from app.cafe import *


def go_to_cafe(friends: list, cafe: Cafe) -> str:
    masks_to_buy = 0
    vaccine_problems = False
    for friend in friends:
        if "vaccine" not in friend:
            vaccine_problems = True
        elif "vaccine" in friend:
                end = friend["vaccine"]["expiration_date"]
                now = date.today()
                diff = end - now
                if str(diff)[0] == "-":
                    vaccine_problems = True
        elif not friend["wearing_a_mask"]:
            masks_to_buy += 1
    if masks_to_buy > 0:
            return f"Friends should buy {masks_to_buy} masks"
    elif vaccine_problems is True:
        return "All friends should be vaccinated"
    else:
        return f"Friends can go to {cafe.name}"
    

    # masks_to_buy = 0
    # vaccine_problems = False
    # for friend in friends:
    #     try:
    #         cafe.visit_cafe(friend)
    #     except (NotVaccinatedError, OutdatedVaccineError):
    #         vaccine_problems = True
    #     except NotWearingMaskError:
    #         masks_to_buy += 1
    #         vaccine_problems = True
    # if vaccine_problems is True:
    #     return "All friends should be vaccinated"
    # if masks_to_buy > 0:
    #     return f"Friends should buy {masks_to_buy} masks"
    # return f"Friends can go to {cafe.name}"


    # for friend in friends:
    #     try:
    #         check_permission(friend)
    #     except (NotVaccinatedError, OutdatedVaccineError):
    #         return "All friends should be vaccinated"
    #     except NotWearingMaskError:
    #         masks_to_buy += 1
    # if masks_to_buy == 0:
    #     return f"Friends can go to {cafe.name}"
    # return f"Friends should buy {masks_to_buy} masks"
