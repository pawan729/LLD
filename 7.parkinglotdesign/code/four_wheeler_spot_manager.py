from parking_spot_manager import ParkingSpotManager
from parking_spot import ParkingSpot
from parking_spot_lookup_strategy import ParkingSpotLookupStrategy
from random_lookup_strategy import RandomLookupStrategy

class FourWheelerSpotManager(ParkingSpotManager):
    #  1. Maintains a list of Four Wheeler Spots only
    #  2. Has its own lookup strategy
    #  3. Has its own lock, to avoid conflicts with other spot managers

    def __init__(self,parking_lot : list[ParkingSpot] , lookup_strategy : ParkingSpotLookupStrategy):
        super().__init__(parking_lot, lookup_strategy)