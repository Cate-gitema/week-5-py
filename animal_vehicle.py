class Car:
    def move(self):
        print("Driving ")

class Plane:
    def move(self):
        print("Flying ")

class Boat:
    def move(self):
        print("Sailing ")

def main():
    # Create a list of different vehicle objects
    vehicles = [Car(), Plane(), Boat()]

    # Call the move() method on each object
    for vehicle in vehicles:
        vehicle.move()

# Only run main if this file is executed directly
if __name__ == "__main__":
    main()
