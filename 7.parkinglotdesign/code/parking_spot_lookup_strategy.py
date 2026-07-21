from abc import ABC, abstractmethod
from parking_spot import ParkingSpot

class ParkingSpotLookupStrategy(ABC):
    @abstractmethod
    def find_parking_spot(self, parking_lot : list[ParkingSpot]) -> ParkingSpot:
        pass