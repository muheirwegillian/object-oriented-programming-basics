# Base Class
class Smartphone:
    def __init__(self, brand, model, storage):
        self.brand = brand
        self.model = model
        self.storage = storage
    
    def call(self, number):
        print(f"{self.brand} {self.model} is calling {number}...")
    
    def info(self):
        print(f"Brand: {self.brand}, Model: {self.model}, Storage: {self.storage}GB")

# Inherited Class (Inheritance + Encapsulation)
class GamingSmartphone(Smartphone):
    def __init__(self, brand, model, storage, gpu_power):
        super().__init__(brand, model, storage)
        self.gpu_power = gpu_power
    
    def play_game(self, game_name):
        print(f"{self.brand} {self.model} is playing {game_name} with {self.gpu_power} GPU power!")

# Create Objects
phone1 = Smartphone("Samsung", "Galaxy S23", 256)
phone2 = GamingSmartphone("Asus", "ROG Phone 7", 512, "High")

# Test Methods
phone1.info()
phone1.call("+256701234567")

phone2.info()
phone2.play_game("Call of Duty Mobile")
