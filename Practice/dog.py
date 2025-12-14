class DOG:
    def __init__(self, name, breed):
        self.name=name
        self.breed=breed
        self.is_sleeping=False
    
    def bark(self):
        return "Woof!"
    
    def sleep(self):
        self.is_sleeping=True
        return f"{self.name} is sleeping"
    
    def wake_up(self):
        self.is_sleeping=False
        return f"{self.name} is now awake"

my_dog=DOG("buddy", "pamelian")
your_dog=DOG("charlie", "Golden Retriver")

print(f"{my_dog.name} is a {my_dog.breed}")
print(your_dog.bark())
print(your_dog.is_sleeping)
print(your_dog.sleep())
print(your_dog.wake_up())
    