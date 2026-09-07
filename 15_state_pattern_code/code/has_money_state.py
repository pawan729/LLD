
from state import State
from selection_state import SelectionState
from vending_machine import VendingMachine
from coin import Coin

class HasMoneyState(State):

    def __init__(self):
        print("currently the vending machine is in has money state")

    def start_product_selection_click(self, machine : VendingMachine):
        machine.set_state(SelectionState())

    def add_coin(self,machine : VendingMachine,coin : Coin):
        machine.get_coint_list().append(coin)

    def refund_full_money(self,machine : VendingMachine) -> list[Coin]:
        ls = machine.get_coint_list()
        machine.set_coint_list([])
        return ls
        
        
