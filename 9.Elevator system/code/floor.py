from external_button import ExternalButton
from elevator_direction import ElevatorDirection
from external_dispatcher import ExternalDispatcher

class Floor:
    def __init__(self,floor_number : int ,external_dispatcher : ExternalDispatcher):
        self.floor_number = floor_number
        self.up_button = ExternalButton(external_dispatcher)
        self.down_button = ExternalButton(external_dispatcher)

    def press_up_button(self):
        self.up_button.pressButton(self.floor_number, ElevatorDirection.UP)

    def press_down_button(self):
        self.down_button.pressButton(self.floor_number, ElevatorDirection.DOWN)