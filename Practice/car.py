class Car: 
    def __init__(self, brand, model, mileage ):
        self.brand=brand
        self.model=model
        self.mileage=mileage

    
    def start(self):
        return "car is now started"
    
    def stop(self):
        return "car is now stopped"
    
    def display_info(self):
        print (f"Car Brand:{self.brand}",
               f"Model:{self.model}", 
               f"Mileage:{self.mileage}", sep="\n")
        
car1=Car("Maruti", "wagnor", 30)

car1.display_info()    
print(car1.start())
print(car1.stop())
