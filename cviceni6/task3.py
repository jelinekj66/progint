class Item:
    def __init__(self, name, unit_price, quantity):
        self.name = name
        self.unit_price = unit_price
        self.quantity = quantity

        def __repr__(self):
            return f"Item=({self.name}, {self.unit_price}, {self.quantity})"

class Warehouse:
    def __init__(self):
        self.items = []

    def add(self, name, unit_price, quantity):
        for item in self.items:
            if item.name == name:
                item.quantity += quantity
            return

        a_item = Item(name, unit_price, quantity)
        self.items.append(a_item)
        return 
    
    def remove(self, name, quantity):
        for item in self.items:
             if item.name == name:
                  if item.quantity < quantity:
                       return False
                  item.quantity -= quantity
                  return True
        return False
    def find(self, name):
         for item in self.items:
              if item.name == name:
                   return item
              return None
         
    def total_value(self):
        total = 0
        for item in self.items:
             total += item.quantity
        return total
    
    def low_stock(self, limit):
        low_items = []
        for item in self.items:
             if item.quantity < limit:
                  print(f" málo zboží: {item.quantity}, limit je {limit} ")
                  low_items.append(item)
                  return low_items
    def report(self):
        print("--- ZPRÁVA O STAVU SKLADU ---")
        for item in self.items:
            print(f"Položka: {item.name} | Ks: {item.quantity} | Cena/ks: {item.unit_price} Kč")
        print(f"Celková hodnota skladu: {self.total_value()} Kč")
        print("----------------------------")

    def __repr__(self):
        return f"Warehouse=({self.items})"
warehouse = Warehouse()
warehouse.add("hridel", 5, 2)
warehouse.add("hridel", 5, 6)
warehouse.add("kolo", 5, 6)
warehouse.remove("kolo", 1)
warehouse.report()