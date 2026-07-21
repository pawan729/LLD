from elevator_schedular import ElevatorSchedular
from elevator_direction import ElevatorDirection

class ExternalDispatcher:
    elevator_schedular : ElevatorSchedular

    def __init__(self,elevator_schedular : ElevatorSchedular):
        self.elevator_schedular = elevator_schedular

    def submit_external_request(self,request_floor : int , direc : ElevatorDirection):
        selected_elevator_controller = self.elevator_schedular.schedule_elevator(request_floor,direc)
        if selected_elevator_controller:
            selected_elevator_controller.enqueue_request(request_floor)