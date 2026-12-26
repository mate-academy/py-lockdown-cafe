class NotVaccinatedError(Exception):
    pass


class OutdatedVaccineError(Exception):
    pass


def go_to_cafe(friends: list[dict]) -> str:
    try:
        for friend in friends:
            if "vaccine" not in friend:
                raise NotVaccinatedError
            if friend["vaccine"]["expiration_date"] < "2022-02-01":
                raise OutdatedVaccineError
    except NotVaccinatedError:
        return "All friends should be vaccinated!"
    except OutdatedVaccineError:
        return "Friends should have an actual vaccine!"
    return "Welcome to the cafe!"
