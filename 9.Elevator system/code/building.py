from floor import Floor
from external_dispatcher import ExternalDispatcher

class Building:
    def __init__(self, num_floors : int,external_dispatcher : ExternalDispatcher):
        self.floors = [Floor(i,external_dispatcher) for i in range(num_floors)]

    def get_floor(self , floor_number : int) -> Floor:
        if floor_number < 0 or floor_number >= len(self.floors):
            raise ValueError("Invalid floor number.")
        return self.floors[floor_number]