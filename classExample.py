class Example:
    def __init__(self, name):
        self.name = name
        
    def greet(self):
         print(f"Hello, {self.name}!")
         
ex = Example("World")
ex.greet()
        