

from state import State
from vending_machine import VendingMachine
from coin import Coin
from idle_state import IdleState

class DispenseState(State):
    def __init__(self, machine : VendingMachine,code : int  ):
        print("currently the vending machine is in dispense state")
        self.dispense_product(machine,code)

    def dispense_product(self,machine : VendingMachine,code : int):
        item = machine.get_inventory().get_item(code)
        print("dispensing product %s" ,item.get_name())
        machine.get_inventory().update_sold_out(code)
        paid_by_user = 0
        for coin in machine.get_coint_list():
            paid_by_user += coin.get_value()
        print("returning change to user %d" ,(paid_by_user - item.get_price()))
        machine.set_coint_list([])
        machine.set_state(IdleState())