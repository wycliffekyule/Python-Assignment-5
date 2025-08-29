class Superhero:
    def __init__(self, name, power, level):
        self.name = name
        self.power = power
        self.level = level
        self.__secret_identity = "Unknown"  # encapsulated attribute

    def show_details(self):
        print(f"Name: {self.name}")
        print(f"Power: {self.power}")
        print(f"Level: {self.level}")

    def attack(self):
        print(f"{self.name} attacks using {self.power}!")

    # Encapsulation: controlled access to secret identity
    def set_secret_identity(self, identity):
        self.__secret_identity = identity

    def reveal_identity(self):
        print(f"{self.name}'s secret identity is {self.__secret_identity}.")

        class FlyingHero(Superhero):           # <- indented block
    def __init__(self, name, power, level, flight_speed):
        super().__init__(name, power, level)
        self.flight_speed = flight_speed

    def fly(self):
        print(f"{self.name} is flying at {self.flight_speed} km/h!")

        hero1 = FlyingHero("SkyBlade", "Wind Slash", 5, 300)

class Vehicle:
    def move(self):
        print("Vehicle is moving...")    # <- indented block

class Car(Vehicle):
    def move(self):
        print("Driving")              # <- indented block

class Plane(Vehicle):
    def move(self):
        print("Flying")              # <- indented block

class Boat(Vehicle):
    def move(self):
        print("Sailing")             # <- indented block
