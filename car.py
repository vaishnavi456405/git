class car:
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year
        
    def display_info(self):
        print(f"car make: {self.make}, model: {self.model}, year:{self.year}")
        
    def start_engine(self):
        print(f"The engine of the {self.year} {self.make} {self.model} is now running.")
        
car1 = car("Toyota", "Corolla", 2020)
car1.display_info()
car1.start_engine()                
        
    