
from item import Item
class ItemSelf:
    code : int
    item : Item
    sold_out  : bool

    def __init__(self, code: int, item: Item):
        self.code = code
        self.item = item
        self.sold_out = False

    def get_code(self) -> int:
        return self.code
    def set_code(self, code: int):
        self.code = code

    def get_item(self) ->Item :
        return self.item

    def set_item(self,item : Item):
        self.item = item

    def is_sold_out(self) -> bool:
        return self.sold_out

    def set_sold_out(self, sold_out : bool)->None : 
        self.sold_out = sold_out