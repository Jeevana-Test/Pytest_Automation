from src.order import Order

class Restaurant:
    def __init__(self):
        self.tables = {}

    def create_order(self, table_number: int):
        self.tables[table_number] = Order(table_number)

    def get_order(self, table_number: int):
        return self.tables.get(table_number)