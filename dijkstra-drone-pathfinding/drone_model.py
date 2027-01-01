# Define the drone class
class Drone:
    def __init__(self, db_row):
        self.drone_id = db_row[0]
        self.make = db_row[1]
        self.model = db_row[2]
        self.mass_kg = db_row[3]
        self.battery_j = db_row[4]
        self.drag_coeff = db_row[5]
        self.area_m2 = db_row[6]

    def __repr__ (self):
        return f"Drone(ID: {self.drone_id}, Make: {self.make}, Model: {self.model}, Mass (kg): {self.mass_kg}, Battery (J): {self.battery_j}, Drag Coefficient: {self.drag_coeff}, Cross-sectional Area: {self.area_m2})"
    