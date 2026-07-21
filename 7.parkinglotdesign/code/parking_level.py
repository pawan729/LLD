
from parking_spot import ParkingSpot
from parking_spot_manager import ParkingSpotManager
from vehicle_type import VehicleType


class ParkingLevel:
    def __init__(self,level_number : int, managers : dict[VehicleType,ParkingSpotManager]):
        self.level_number = level_number
        self.managers = managers
    
    def get_level_number(self) -> int:
        return self.level_number
    
    def park_vehicle(self,vehicle_type : VehicleType) -> ParkingSpot:
        if vehicle_type in self.managers:
            return self.managers[vehicle_type].park()
        else:
            return None
    def unpark_vehicle(self,vehicle_type : VehicleType,parking_spot : ParkingSpot) -> None:
        if vehicle_type in self.managers:
            self.managers[vehicle_type].unpark(parking_spot)

    def has_free_spot(self,vehicle_type : VehicleType) -> bool:
        if vehicle_type in self.managers:
            return self.managers[vehicle_type].has_free_spot()
        else:
            return False