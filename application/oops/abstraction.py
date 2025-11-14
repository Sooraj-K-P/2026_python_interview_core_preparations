from abc import ABC, abstractmethod

# Abstract class
class Vehicle(ABC):
    
    @abstractmethod
    def start_engine(self):
        pass  # No implementation

    @abstractmethod
    def stop_engine(self):
        pass

# Subclass must implement abstract methods
class Car(Vehicle):
    
    def start_engine(self):
        print("Car engine started")
    
    def stop_engine(self):
        print("Car engine stopped")

# Attempting to create Vehicle object will raise an error
# vehicle = Vehicle()  # ❌ Error

# Correct usage
my_car = Car()
my_car.start_engine()  # Output: Car engine started
my_car.stop_engine()   # Output: Car engine stopped
