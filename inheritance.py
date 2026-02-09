class vehicles():

    def __init__(self, speed, name, mileage):
        self.speed= speed
        self.name= name
        self.mileage= mileage

class bus(vehicles):
    pass 

school_bus= bus(170, 'schoolbus', 70)
print("The speed of the bus is: {}. The name of the bus is: {}. the mileage of the bus is: {}".format(school_bus.speed, 
school_bus.name, school_bus.mileage))