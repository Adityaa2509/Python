class Car:
    carCount = 0
    def __init__(self,brand,model):
      self.__brand = brand
      self.model = model
      Car.carCount += 1        
    def fullName(self):
      return self.__brand + " " + self.model  
    
    def get_brand(self):
       return self.__brand + " !"
    
    def fuel_type(self):
        return "Petrol"

    @staticmethod 
    def generalDescription():
       return "This is a cars.It has 4 wheels generally and it is used for transportation."


class ElectricCar(Car):
    def __init__(self,brand,model,batterySize):
       super().__init__(brand,model)
       self.BatterySize = batterySize


    def fuel_type(self):
       return "Electric"
        


car1 = Car("Toyota","Corolla")
#print(car1.__brand)
print(car1.model)
print(car1.fullName())

car2 = Car("Honda","Civic")
#print(car2.__brand)
print(car2.model)
print(car2.fullName())
print(car2.fuel_type())


car3 = ElectricCar("Tesla","Model S","85 Kwh")
#print(car3.__brand)
print(car3.model)
print(car3.BatterySize)
print(car3.fullName())
print(car2.get_brand())
print(car3.fuel_type())

print(Car.carCount)

print(Car.generalDescription())
print(car3.generalDescription())
print(car1.generalDescription())

print(isinstance(car3,Car))
print(isinstance(car3,ElectricCar))
print(isinstance(car1,ElectricCar))
print(isinstance(car1,Car))

class Battery:
   def battery_info(self):
      return "This is battery" 

class Engine:
   def engine_info(self):
      return "This is Engine" 

class ElectricCar2(Car,Battery,Engine):
    pass

my_new_tesla = ElectricCar2("Tesla","Model 3")

print(my_new_tesla.engine_info())
print(my_new_tesla.battery_info())