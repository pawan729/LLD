from abc import ABC, abstractmethod     
from elevator_controller import ElevatorController
from elevator_direction import ElevatorDirection

class ElevatorSelectionStrategy(ABC):
    @abstractmethod
    def select_elevator(self, elevator_controllers : list[ElevatorController] , request_floor : int , direc : ElevatorDirection) -> ElevatorController:
        pass