from dataclasses import dataclass

@dataclass(frozen=True)
class Driver:
    driverId: str
    forename: str
    surname: str
