#Inheritance - Property of Object Oriented Programming
class vehicle:
    def __init__(self,name,max_speed,mileage):
        self.name=name
        self.max_speed=max_speed
        self.mileage=mileage

class car(vehicle):
    pass
car1=car("western star 5700xe",210,670)
print(car1.name,car1.max_speed,car1.mileage)
car2=car("Tesla semi truck",250,210)
print(car2.name,car2.max_speed,car2.mileage)  