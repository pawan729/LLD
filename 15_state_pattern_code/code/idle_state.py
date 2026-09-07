from state import State
from vending_machine import VendingMachine
from has_money_state import HasMoneyState
from item import Item

class IdleState(State):
    def __init__(self):
        print("currently the vending machine is in idle state")

    def insert_coin_click(self,machine : VendingMachine):
        machine.set_state(HasMoneyState())

    def update_inventory(self,machine : VendingMachine , item : Item , code : int):
        # in python mutable things are returned as refernce always
        machine.get_inventory().add_item(item,code)

        
    
        

    

    

    



