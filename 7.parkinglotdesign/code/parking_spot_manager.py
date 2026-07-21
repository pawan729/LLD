from parking_spot import ParkingSpot
from parking_spot_lookup_strategy import ParkingSpotLookupStrategy
import threading

class ParkingSpotManager:
    def __init__(self, parking_lot : list[ParkingSpot] , lookup_strategy : ParkingSpotLookupStrategy):
        self.parking_lot = parking_lot
        self.lookup_strategy = lookup_strategy
        self.lock = threading.Lock()

    def park(self)->ParkingSpot:
        with self.lock:
            spot = self.lookup_strategy.find_parking_spot(self.parking_lot)
            if spot is not None:
                spot.occupy_spot()
                return spot
            else:
                return None
            
    def unpark(self,parking_spot : ParkingSpot):
        with self.lock:
            parking_spot.release_spot()

    def has_free_spot(self)->bool:
        for spot in self.parking_lot:
            if spot.is_free_spot():
                return True                 
        return False

    
