class Bottle:
    def __init__(self, brand, color, capacity,id):
        self.brand=brand
        self.color=color
        self.capacity=capacity
        self.id=id


    def display(self):
        print(f"-----------------ID: {self.id}----------------------")
        print(f"Bottle Brand: {self.brand}")
        print( f"Bottle Color: {self.color}")
        print(f"Bottle Capacity: {self.capacity}")
        
        
bottle1=Bottle("Tupperware", "Red", 2,1)
bottle2=Bottle("Borosil", "Grey", 1,2)
bottle3=Bottle("Milton", "Blue", 2,3)

bottle1.display()
bottle2.display()
bottle3.display()