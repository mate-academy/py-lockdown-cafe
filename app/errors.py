class VaccineError(Exception):
    def __init__(self, message: str, *args) -> None:
        super().__init__(args)
        self.message = message

    def __str__(self) -> str:
        return self.message


class NotVaccinatedError(VaccineError):
    def __init__(self, message: str, *args) -> None:
        super().__init__(message, args)


class OutdatedVaccineError(VaccineError):
    def __init__(self, message: str, *args) -> None:
        super().__init__(message, args)


class NotWearingMaskError(Exception):
    def __init__(self, message: str, *args) -> None:
        super().__init__(args)
        self.message = message

    def __str__(self) -> str:
        return self.message
