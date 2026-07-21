from elevator_car import ElevatorCar
from elevator_controller import ElevatorController
from elevator_schedular import ElevatorSchedular
from external_dispatcher import ExternalDispatcher
from building import Building
from internal_button import InternalButton
from threading import Thread
from least_busy_strategy import LeastBusyStrategy
from nearest_elevator_strategy import NearestElevatorStrategy
import time

def main():
    print("Starting elevator system...")
    elevator_car1 = ElevatorCar(1)
    car1_controller = ElevatorController(elevator_car1)

    elevator_car2 = ElevatorCar(2)
    car2_controller = ElevatorController(elevator_car2)

    internal_button1 = InternalButton(car1_controller)
    internal_button2 = InternalButton(car2_controller)

    elevator_schedular = ElevatorSchedular([car1_controller, car2_controller], NearestElevatorStrategy())
    external_dispatcher = ExternalDispatcher(elevator_schedular)

    building = Building(10, external_dispatcher)
    print("Building initialized with 10 floors")

    run_controller1 = Thread(target=car1_controller.run)
    run_controller2 = Thread(target=car2_controller.run)

    print("Starting elevator threads...")
    run_controller1.start()
    run_controller2.start()

    print("Pressing buttons...")
    building.get_floor(2).press_up_button()
    # time.sleep(20)

    building.get_floor(9).press_down_button()
    time.sleep(20)

    internal_button1.pressButton(9)
    internal_button2.pressButton(1)

    time.sleep(20)

    building.get_floor(7).press_down_button()


    # time.sleep(50)
    # building.get_floor(5).press_down_button()
    # time.sleep(10)
    
    print("Waiting for threads to complete...")
    
    print("Done!")

if __name__ == "__main__":
    main()





    