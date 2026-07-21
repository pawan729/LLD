from external_dispatcher import ExternalDispatcher
from elevator_direction import ElevatorDirection

class ExternalButton:
    def __init__(self,external_dispatcher : ExternalDispatcher):
        self.external_dispatcher = external_dispatcher

    def pressButton(self,request_floor : int , direc : ElevatorDirection):
        print("External button pressed.")
        self.external_dispatcher.submit_external_request(request_floor,direc)