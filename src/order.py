from src.menu import Menu

class Order:
      def __init__(self, table_number: int):
            self.table_number = table_number
            self.menu = Menu()
            self.ordered_items = []
      def add_item(self, item_name: str):
            price = self.menu.get_price(item_name)
            if price is None:
                  raise ValueError("Item not in menu")
            self.ordered_items.append((item_name, price))

      def get_total(self) -> float:
            return sum(price for _, price in self.ordered_items)

      def get_items(self):
            return [item for item, _ in self.ordered_items]