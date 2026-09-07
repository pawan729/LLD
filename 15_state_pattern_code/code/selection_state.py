
from state import State
from vending_machine import VendingMachine
from dispense_state import DispenseState
from coin import Coin

class SelectionState(State):
    def __init__(self):
        print("currently the vending machine is in selection state")

    def choose_product(self,machine : VendingMachine,code : int):
        machine.get_inventory().get_item(code)
        paid_by_user = 0
        for coin in machine.get_coint_list():
            paid_by_user += coin.get_value()
        if not machine.get_inventory().get_item(code):
            print("product is not available")
            return

        if paid_by_user >= machine.get_inventory().get_item(code).get_price() :
            print("product is available and paid by user is enough")
            machine.set_state(DispenseState(machine,code))
        else :
            print("product is available but paid by user is not enough")
            print("returning full money to user %d" ,paid_by_user)
            self.refund_full_money(machine)
            raise Exception("paid by user is not enough")


    def refund_full_money(self,machine : VendingMachine) -> list[Coin]:
            ls = machine.get_coint_list()
            machine.set_coint_list([])
            return ls

        

    