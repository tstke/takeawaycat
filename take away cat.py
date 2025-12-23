class Product:
    def __init__(self, record_id, name, price):
        self.record_id = record_id
        self.name = name
        self.price = price

    def get_details(self):
        return f"{self.record_id} | {self.name} | ${self.price:.2f}"

    def calculate_discount(self):
        return self.price * 0.05


class Electronics(Product):
    def __init__(self, record_id, name, price, warranty):
        super().__init__(record_id, name, price)
        self.warranty = warranty

    def get_details(self):
        return f"Electronics | {super().get_details()} | Warranty: {self.warranty} months"

    def calculate_discount(self):
        return self.price * 0.10


class Clothing(Product):
    def __init__(self, record_id, name, price, size):
        super().__init__(record_id, name, price)
        self.size = size

    def get_details(self):
        return f"Clothing | {super().get_details()} | Size: {self.size}"

    def calculate_discount(self):
        return self.price * 0.15


class RetailApp:
    def __init__(self):
        self.inventory = [
            Electronics("E01", "Laptop", 1200, 24),
            Electronics("E02", "Phone", 800, 12),
            Clothing("C01", "T-Shirt", 25, "L"),
            Clothing("C02", "Jeans", 50, "M")
        ]

    def add_record(self):
        p_type = input("1.Electronics  2.Clothing: ")
        record_id = input("ID: ")
        name = input("Name: ")
        price = float(input("Price: "))

        if p_type == "1":
            warranty = input("Warranty months: ")
            self.inventory.append(Electronics(record_id, name, price, warranty))
        else:
            size = input("Size: ")
            self.inventory.append(Clothing(record_id, name, price, size))

        print("Product added")

    def view_records(self):
        for p in self.inventory:
            print(p.get_details())

    def search_record(self):
        rid = input("Enter product ID: ")
        for p in self.inventory:
            if p.record_id == rid:
                return p
        print("Product not found")
        return None

    def update_record(self):
        p = self.search_record()
        if p:
            name = input("New name: ")
            price = input("New price: ")

            if name:
                p.name = name
            if price:
                p.price = float(price)

            print("Updated successfully")

    def process_payment(self):
        p = self.search_record()
        if p:
            discount = p.calculate_discount()
            total = p.price - discount

            print("Total:", total)
            method = input("1.Card  2.Mpesa: ")

            if method == "1":
                print("Paid by Card")
            else:
                print("Paid by Mpesa")

    def run(self):
        while True:
            print("\n1.Add  2.View  3.Search  4.Update  5.Buy  6.Exit")
            choice = input("Choice: ")

            if choice == "1":
                self.add_record()
            elif choice == "2":
                self.view_records()
            elif choice == "3":
                self.search_record()
            elif choice == "4":
                self.update_record()
            elif choice == "5":
                self.process_payment()
            elif choice == "6":
                break
            else:
                print("Invalid option")


app = RetailApp()
app.run()