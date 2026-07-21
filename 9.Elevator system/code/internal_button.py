from elevator_controller import ElevatorController
from elevator_direction import ElevatorDirection

class InternalButton:
    def __init__(self, elevator_controller : ElevatorController):
        self.elevator_controller = elevator_controller

    def pressButton(self,destination_floor : int):
        print("Internal button pressed.")
        self.elevator_controller.enqueue_request(destination_floor)