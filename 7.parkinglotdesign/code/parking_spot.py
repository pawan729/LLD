
class ParkingSpot:
    def __init__(self, spot_id : str):
        self.spot_id = spot_id
        self.is_free = False

    def is_free_spot(self) -> bool:
        return self.is_free

    def occupy_spot(self):
        self.is_free = False
    
    def release_spot(self):
        self.is_free = True

    def get_spot_id(self) -> str:
        return self.spot_id
    