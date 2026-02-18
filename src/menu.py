class Menu:
    def __init__(self):
        self.items = {
            "pizza": 12.0,
            "burger": 8.0,
            "pasta": 10.0,
            "coffee": 3.0
        }

    def get_price(self, item_name: str):
        return self.items.get(item_name)

    def add_item(self, item_name: str, price: float):
        self.items[item_name] = price