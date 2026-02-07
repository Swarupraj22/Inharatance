class vehicle:
    def __init__(self,name,max_speed,mileage):
        self.name=name
        self.max_speed=max_speed
        self.mileage=mileage


class Bus(vehicle):
    pass


School_Bus=Bus("Volvo",180,12)
print("School Bus Name:",School_Bus.name,"\nThe max speed of bus is:",School_Bus.max_speed,"\nThe milage speed of bus is:",School_Bus.mileage)