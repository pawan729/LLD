from elevator_selection_strategy import ElevatorSelectionStrategy
from elevator_controller import ElevatorController
from elevator_direction import ElevatorDirection

class NearestElevatorStrategy(ElevatorSelectionStrategy):
    def select_elevator(self, elevator_controllers : list[ElevatorController] , request_floor : int , direc : ElevatorDirection) -> ElevatorController:
        nearest_elevator = None
        nearest_distance = int(1e9)

        for elevator_controller in elevator_controllers:
            if elevator_controller.elevator_car.moving_direc == direc and ((direc == ElevatorDirection.UP and elevator_controller.elevator_car.current_floor <= request_floor) or (direc == ElevatorDirection.DOWN and elevator_controller.elevator_car.current_floor >= request_floor)):
                distance = abs(elevator_controller.elevator_car.current_floor - request_floor)
                if distance < nearest_distance:
                    nearest_distance = distance
                    nearest_elevator = elevator_controller

            else :
                if elevator_controller.elevator_car.moving_direc != direc and elevator_controller.elevator_car.moving_direc != ElevatorDirection.IDLE:
                    if elevator_controller.elevator_car.moving_direc == ElevatorDirection.UP:
                        if len(elevator_controller.min_heap) > 0:
                            distance = abs(elevator_controller.min_heap[len(elevator_controller.min_heap) - 1] - request_floor) + abs(elevator_controller.elevator_car.current_floor - elevator_controller.min_heap[len(elevator_controller.min_heap) - 1])
                            if distance < nearest_distance:
                                nearest_distance = distance
                                nearest_elevator = elevator_controller  
                    elif elevator_controller.elevator_car.moving_direc == ElevatorDirection.DOWN :
                        if len(elevator_controller.max_heap) > 0:
                                distance = abs(-1*elevator_controller.max_heap[len(elevator_controller.max_heap) - 1] - request_floor) + abs(elevator_controller.elevator_car.current_floor - -1*elevator_controller.max_heap[len(elevator_controller.max_heap) - 1])
                                if distance < nearest_distance:
                                    nearest_distance = distance
                                    nearest_elevator = elevator_controller  

            if request_floor < nearest_distance and elevator_controller.elevator_car.moving_direc == ElevatorDirection.IDLE:
                nearest_distance = request_floor
                nearest_elevator = elevator_controller

        return nearest_elevator
                        

            

