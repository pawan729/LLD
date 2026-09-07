from state import State
from coin import Coin
from inventory import Inventory
from idle_state import IdleState

class VendingMachine:
    state : State
    coint_list = list[Coin]
    inventory : Inventory

    def __init__(self):
        self.state = IdleState()
        self.inventory = Inventory(10)
        self.coint_list = []

    def get_state(self):
        return self.state

    def set_state(self,state : State):
        self.state = state

    def get_coint_list(self):
        return self.coint_list

    def set_coin_list(self,ls : list[Coin]):
        self.coint_list = ls

    def get_inventory(self):
        return self.inventory

    def set_inventory(self,inventory : Inventory):
        self.inventory = self.inventory


