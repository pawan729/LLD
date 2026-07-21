from vehicle_type import VehicleType

class Vehicle:
    def __init__(self , vehicle_number:str , vehicle_type : VehicleType):
        self.vehicle_number = vehicle_number
        self.vehicle_type = vehicle_type

    def get_vehicle_number(self) -> str:
        return self.vehicle_number
    
    def get_vehicle_type(self) -> VehicleType:
        return self.vehicle_type

    