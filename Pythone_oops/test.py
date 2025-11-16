class Bottle:

    def __init__(self, id, brand, capacity, color, material):
        self.id = id
        self.brand = brand
        self.capacity = capacity
        self.color = color
        self.material = material
        print(f"Bottle created with id {self.id}")

    def display(self):
        print(f"-------------------------- id: {self.id} --------------------")
        print(f"Bottle brand: {self.brand}, color: {self.color}")
        print(f"Bottle capacity: {self.capacity}, material: {self.material}")


Bottle1 = Bottle(1, "Tupperware", 2, "red", "plastic")
Bottle2 = Bottle(2, "Tupperware", 1.5, "red", "metal")
Bottle3 = Bottle(3, "Tupperware", 1, "red", "aluminium")
Bottle4 = Bottle(4, "Tupperware", 2.5, "red", "steel and plastic")
Bottle5 = Bottle(5, "Tupperware", 3, "red", "plastic")

Bottle1.display()
Bottle2.display()
Bottle3.display()
Bottle4.display()
Bottle5.display()
