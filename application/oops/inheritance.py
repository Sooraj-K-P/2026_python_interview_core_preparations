# Parent class
class Vehicle:
    def start_engine(self):
        print("Engine started")

# Child class
class Car(Vehicle):
    def play_music(self):
        print("Playing music")

# Usage
my_car = Car()
my_car.start_engine()  # Inherited from Vehicle
my_car.play_music()    # Defined in Car
