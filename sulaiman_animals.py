class animals:
    def __init__(self,Name,Speed,Strength,Jumping_Ability,Durablity):
        self.Name = Name
        self.Speed = Speed
        self.Strength = Strength
        self.Jumping_Ability = Jumping_Ability
        self.Durability = Durablity
    def display_animals(self):
        print("Name : {}".format(self.Name))
        print("Speed : {} mph".format(self.Speed))
        print("Strength : {} psi".format(self.Strength))
        print("Jumping_Ability : {} feet".format(self.Jumping_Ability))
        print("Durability : {} years".format(self.Durability))
class stamina_level(animals):
    def set_stamina_level(self,stamina):
        self.stamina = stamina
    def get_stamina_level(self):
        return (self.stamina)
    def display_stamina(self):
        self.display_animals()
        print("Stamina : {}".format(self.stamina))
class speed_level(animals):
    def set_speed_level(self,speed):
        self.speed = speed
    def get_speed_level(self):
        return (self.speed)
    def display_speed(self):
        self.display_animals()
        print("Stamina : {}".format(self.speed))
class panther_nocturnal(animals):
    def set_nocturnal_animal(self,nocturnal):
        self.nocturnal = nocturnal
    def get_nocturnal_animal(self):
        return self.nocturnal
    def display_nocturnal(self):
        self.display_animals()
        print("Nocturnal : {}".format(self.nocturnal))
class poison_snake(animals):
    def set_poison_snake(self,poison):
        self.poison = poison
    def get_poison_snake(self):
        return self.poison
    def display_poison(self):
        self.display_animals()
        print("Venom : {} mg".format(self.poison))
class leopard_speed(animals):
    def set_leopard_speed(self,leo_speed):
        self.leo_speed = leo_speed
    def get_leopard_speed(self):
        return self.leo_speed
    def display_leopard(self):
        self.display_animals()
        print("Stamina : {}".format(self.leo_speed))
print("*****TIGER*****")
animals_object = stamina_level("Tiger",40,1050,16,20)
animals_object.set_stamina_level("Mid-speed")
print(animals_object.get_stamina_level())
animals_object.display_stamina()

print("*****GORILLA*****")
animals_object = speed_level("Gorilla",50,1300,"3 to 4",40)
animals_object.set_speed_level("Low-Mid")
print(animals_object.get_speed_level())
animals_object.display_speed()

print("*****PANTHER*****")
animals_object_2 = panther_nocturnal("Panther","30-40","1500-2000",40,20)
animals_object_2.set_nocturnal_animal("Yes")
print(animals_object_2.get_nocturnal_animal())
animals_object_2.display_nocturnal()

print("*****LION*****")
animals_object = stamina_level("Lion",50,"650-1000",36,"10-14")
animals_object.set_stamina_level("Low-High")
print(animals_object.get_stamina_level())
animals_object.display_stamina()

print("*****KING-COBRA*****")
animals_object = poison_snake("King-Cobra",12,"400-500 mg","3-4",20)
animals_object.set_poison_snake("400-600")
print(animals_object.get_poison_snake())
animals_object.display_poison()

print("*****GREAT WHITE SHARK *****")
animals_object_2 = panther_nocturnal("White Shark","25-35","4000 pounds",15,70)
animals_object_2.set_nocturnal_animal("No")
print(animals_object_2.get_nocturnal_animal())
animals_object_2.display_nocturnal()

print("*****LEOPARD*****")
animals_object = leopard_speed("Leopard",36.5,"300-400","10-20 vertical to horizontal","10-15")
animals_object.set_leopard_speed("Mid-High")
print(animals_object.get_leopard_speed())
animals_object.display_leopard()