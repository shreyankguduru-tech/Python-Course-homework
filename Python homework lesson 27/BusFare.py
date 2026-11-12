class Vehicle:
    def calculate_fare(self):
        seating_capacity = 50
        return seating_capacity * 100


class Bus(Vehicle):
    def calculate_fare(self):
        total_fare = super().calculate_fare()
        maintenance_charge = total_fare * 0.10
        return int(total_fare + maintenance_charge)


bus = Bus()
print("Totol Bis Fare:", bus.calculate_fare())