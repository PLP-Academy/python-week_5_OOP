# polymorphism.py

class Vehicle:
    def move(self):
        """Return a string describing how the vehicle moves."""
        raise NotImplementedError("Subclasses must implement this method!")

class Car(Vehicle):
    def move(self):
        """Return a string describing how the car moves."""
        return "Driving 🚗"

class Plane(Vehicle):
    def move(self):
        """Return a string describing how the plane moves."""
        return "Flying ✈️"

class Boat(Vehicle):
    def move(self):
        """Return a string describing how the boat moves."""
        return "Sailing ⛵"

# Example usage
if __name__ == "__main__":
    vehicles = [Car(), Plane(), Boat()]

    for v in vehicles:
        print(v.move())
