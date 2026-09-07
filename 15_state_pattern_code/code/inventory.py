
from item_self import ItemSelf
from item import Item

class Inventory:
    inventory_ls : list[ItemSelf] 

    def __init__(self, sz : int):
        start_code = 101
        self.inventory_ls = []
        for i in range(sz):
            self.inventory_ls[i] = ItemSelf()
            self.inventory_ls[i].set_code(start_code)
            self.inventory_ls[i].is_sold_out(True)

    def get_inventiry(self) -> list[ItemSelf]:
        return self.inventory_ls

    def set_inventory(self, ls : list[ItemSelf]) :
        self.inventory_ls = ls

    def add_item(self , item : Item , code : int):
        for itemself in self.inventory_ls:
            if(itemself.get_code() == code):
                if itemself.is_sold_out == True:
                    itemself.set_item(item)
                    itemself.set_sold_out(False)
                    break
                else:
                    print("product already there")
                    break

    def get_item(self , code : int):
        for itemSelf in self.inventory_ls:
            if(itemSelf.code == code):
                if itemSelf.is_sold_out():
                    print("Item already sold out")
                else:
                    return itemSelf.get_item()
                break

    def update_sold_out(self , code : int):
        for itemSelf in self.inventory_ls:
            if(itemSelf.code == code):
                itemSelf.set_sold_out(True)
            break

