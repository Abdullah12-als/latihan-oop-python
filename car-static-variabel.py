class Car:
    version = '1.0'
    note = "made in china" 


    def __init__(self, name, manufacturer, year, description):
        self.name = name
        self.manufacturer = manufacturer
        self.year = year
        self.description= description

    def info(self):
        print(f"version: {Car.version}")
        print(f"note: {Car.note}")
        print(f"Car name: {self.manufacturer} {self.name}")
        print(f"Description: {self.description}")
        print(f"Year released: {self.year}")

car1 = Car("M3 GTR", "BMw", 2001, "MOBIL MBW")
car1.info()
