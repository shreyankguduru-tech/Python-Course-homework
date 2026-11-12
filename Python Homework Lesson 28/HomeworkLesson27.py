class Vehicle:
    def __init__(self, seatingCapacity):
        self.seatingCapacity = seatingCapacity

    def fare(self):
        return self.seatingCapacity * 100


class Bus(Vehicle):
    def fare(self):
        totalFare = super().fare()
        maintenanceCharge = totalFare * 0.10
        return totalFare + maintenanceCharge


bus = Bus(50)
print("Total Bus Fare =", bus.fare())