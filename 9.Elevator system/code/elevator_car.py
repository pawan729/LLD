import time

from elevator_direction import ElevatorDirection
from door import Door
import logging

logger = logging.getLogger(__name__)

class ElevatorCar:
    id : int
    current_floor : int
    door : Door
    moving_direc : ElevatorDirection
    next_floor_stoppage : int

    def __init__(self,id : int):
        self.id = id
        self.current_floor = 0
        self.moving_direc = ElevatorDirection.IDLE
        self.door = Door()
        self.next_floor_stoppage = 0


    # def move_elevator(destination_floor : int):

    def show_display(self):
        logging.info(f"Elevator {self.id} in current floor {self.current_floor} moving in {self.moving_direc} direction" )

    def set_current_floor(self,floor : int):
        self.current_floor = floor

    def move_elevator(self,destination_floor : int):

        self.next_floor_stoppage = destination_floor
        self.show_display()

        if self.current_floor == self.next_floor_stoppage:
            self.door.open_door()
            logger.info("Already in the requested floor")
            return

        start_floor = self.current_floor
        self.door.close_door()

        if self.current_floor < destination_floor:
            self.moving_direc = ElevatorDirection.UP

            for i in range(start_floor+1,self.next_floor_stoppage+1):
                try:
                    time.sleep(2)
                except Exception as e:
                    logger.warning(e)
                self.set_current_floor(i)
                self.show_display()
            logger.info(f"reached the destionation {self.current_floor}")
            self.door.open_door()

        else:
            self.moving_direc = ElevatorDirection.DOWN
            for i in range(start_floor+1,self.next_floor_stoppage-1,-1):
                try:
                    time.sleep(2)
                except Exception as e:
                    logger.warning(e)
                self.set_current_floor(i)
                self.show_display()
            logger.info(f"reached the destionation {self.current_floor}")
            self.door.open_door()

    
# ec = ElevatorCar(123)
# ec.move_elevator(5)
# ec.move_elevator(1)
# ec.move_elevator(8)

