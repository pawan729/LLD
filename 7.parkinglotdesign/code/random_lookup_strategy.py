from parking_spot_lookup_strategy import ParkingSpotLookupStrategy
from parking_spot import ParkingSpot

class RandomLookupStrategy(ParkingSpotLookupStrategy):
    def find_parking_spot(self,parking_lot : list[ParkingSpot]) -> ParkingSpot:
        for spot in parking_lot:
            if spot.is_free_spot():
                return spot
        return None