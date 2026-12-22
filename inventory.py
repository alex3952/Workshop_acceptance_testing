class InventoryManager:
    def __init__(self):
        self._products = {}

    def add_product(self, name, quantity):
        if name in self._products or quantity < 0:
            return False
        self._products[name] = quantity
        return True

    def list_products(self):
        return self._products.copy()

    def update_quantity(self, name, quantity):
        if name not in self._products or quantity < 0:
            return False
        self._products[name] = quantity
        return True

    def remove_product(self, name):
        if name not in self._products:
            return False
        del self._products[name]
        return True


if __name__ == "__main__":
    inventory = InventoryManager()
    inventory.add_product("Coffee", 10)
    inventory.add_product("Sugar", 5)
    print("Inventory:", inventory.list_products())
