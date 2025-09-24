class automobile:
    def __init__(self):
        self.cars = {}
    def add_cars(self,car_name,car_quantity):
        self.cars[car_name] = car_quantity
    def remove_cars(self,car_name):
        del self.cars[car_name]
    def update_quantity(self,car_name,new_car_quantity):
        self.cars[car_name] = new_car_quantity
    def update_new_car(self,new_car,car_quantity):
        self.cars[new_car] = car_quantity
    def get_cars(self):
        push_cars = list(self.cars.keys())
        return push_cars
cars_obj = automobile()
cars_obj.add_cars("BMW-M5",2)
cars_obj.add_cars("Lamborghini-Avendator",1)
cars_obj.add_cars("Audi-A5",5)
print(cars_obj.cars)
print(cars_obj.get_cars())
cars_obj.remove_cars("BMW-M5")
print(cars_obj.cars)
cars_obj.update_quantity("Audi-A5",1)
print(cars_obj.cars)
cars_obj.update_new_car("BENZ",1)
print(cars_obj.cars)