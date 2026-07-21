from door_state import DoorState
import logging

logging.basicConfig(
    level = logging.INFO,
    format = "%(name)s - %(levelname)s - %(message)s"
)

class Door:
    ds : DoorState

    def __init__(self):
        self.ds = DoorState.CLOSE

    def open_door(self):
        logging.info("opening the door")
        self.ds = DoorState.OPEN
    
    def close_door(self):
        logging.info("closing the door")
        self.ds = DoorState.CLOSE

ds = DoorState.CLOSE
d = Door()

# d.open_door()
# d.close_door()

