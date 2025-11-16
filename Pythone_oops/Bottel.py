class Bottle:

    def __init__(self, id, brand, capacity, color, material):
        self.id=id
        self.brand=brand
        self.capacity=capacity
        self.color=color
        self.material=material
        print(f"Bottle created with id {self.id}")

    def display(self):
        print(f"--------------------------id: {self.id}--------------------")
        print(f"Bottle brand: {self.brand}, color : {self.color}")
        print(f"Bottle capacity: {self.capacity}, material : {self.material}")


Bottel1=Bottle(1, "tumperwear ",2,"red ","plastic ")
Bottel2=Bottle(2, "tumperwear ",1.5,"blue ","mattel ")
Bottel3=Bottle(3, "tumperwear ",1,"yellow ","alluminium ")
Bottel4=Bottle(4, "tumperwear ",2.5,"red ","steel and plastic ")
Bottel5=Bottle(5, "tumperwear ",3,"grey ","plastic ")

Bottel1.display()
Bottel2.display()
Bottel3.display()
Bottel4.display()
Bottel5.display()
