from elevator_selection_strategy import ElevatorSelectionStrategy
from elevator_controller import ElevatorController
from elevator_direction import ElevatorDirection

class ElevatorSchedular:
    elevator_controllers : list[ElevatorController]
    elevator_selection_strategy : ElevatorSelectionStrategy

    def __init__(self,elevator_controllers : list[ElevatorController],elevator_selection_strategy : ElevatorSelectionStrategy):
        self.elevator_controllers = elevator_controllers
        self.elevator_selection_strategy = elevator_selection_strategy

    def set_elevator_selection_strategy(self,elevator_selection_strategy : ElevatorSelectionStrategy):
        self.elevator_selection_strategy = elevator_selection_strategy

    def schedule_elevator(self,request_floor : int , direc : ElevatorDirection):
        selected_elevator_controller = self.elevator_selection_strategy.select_elevator(self.elevator_controllers,request_floor,direc)
        return selected_elevator_controller