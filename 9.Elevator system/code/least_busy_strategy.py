from elevator_selection_strategy import ElevatorSelectionStrategy
from elevator_controller import ElevatorController
from elevator_direction import ElevatorDirection

class LeastBusyStrategy(ElevatorSelectionStrategy):
    def select_elevator(self, elevator_controllers : list[ElevatorController] , request_floor : int , direc : ElevatorDirection) -> ElevatorController:
        least_busy_elevator = None
        least_busy_count = int(1e9)

        for elevator_controller in elevator_controllers:
            pending_requests = len(elevator_controller.min_heap) + len(elevator_controller.max_heap)
            if pending_requests < least_busy_count:
                least_busy_count = pending_requests
                least_busy_elevator = elevator_controller
        return least_busy_elevator