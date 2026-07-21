import heapq
import time
from elevator_car import ElevatorCar
import logging

from elevator_direction import ElevatorDirection  

logger = logging.getLogger(__name__)

class ElevatorController:
    elevator_car : ElevatorCar
    min_heap : list
    max_heap : list

    def __init__(self,elevator_car : ElevatorCar):
        self.elevator_car = elevator_car
        self.min_heap = []
        self.max_heap = []
        heapq.heapify(self.min_heap)
        heapq.heapify(self.max_heap)

    def enqueue_request(self,destination_floor : int):
        if destination_floor == self.elevator_car.next_floor_stoppage:
            return

        if destination_floor < self.elevator_car.next_floor_stoppage:
            if destination_floor not in self.max_heap:
                heapq.heappush(self.max_heap,-destination_floor)
        else:
            if destination_floor not in self.min_heap:
                heapq.heappush(self.min_heap,destination_floor)

    def run(self):
        while True:
            if not self.min_heap and not self.max_heap:
                try:
                    time.sleep(1)
                    self.elevator_car.moving_direc = ElevatorDirection.IDLE
                    logger.info("No pending request, elevator is idle")
                except Exception as e:                    
                    logger.warning(e)
                continue
            
            while self.min_heap:
                floor : int = heapq.heappop(self.min_heap)
                logger.info(f"Processing request for floor {floor} by the elevator car {self.elevator_car.id} currently in floor {self.elevator_car.current_floor}")
                self.elevator_car.move_elevator(floor)

            while self.max_heap:
                floor : int = heapq.heappop(self.max_heap)
                logger.info(f"Processing request for floor {floor} by the elevator car {self.elevator_car.id} currently in floor {self.elevator_car.current_floor}")
                self.elevator_car.move_elevator(-floor)

ec = ElevatorCar(123)

controller = ElevatorController(ec)
# controller.enqueue_request(5)
# controller.enqueue_request(3)   
# controller.enqueue_request(7)
# controller.enqueue_request(7)
# controller.run()
# controller.enqueue_request(5)
# controller.enqueue_request(7)
# controller.run()






        


    

    
