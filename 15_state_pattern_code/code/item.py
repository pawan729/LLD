from item_type import ItemType

class Item:
    type : ItemType
    price : int

    def __init__(self, type: ItemType, price: int):
        self.type = type
        self.price = price

    def get_type(self) -> ItemType:
        return self.type

    def get_price(self)->int:
        return self.price

    def set_type(self, type: ItemType):
        self.type = type

    def set_price(self, price: int):
        self.price = price 