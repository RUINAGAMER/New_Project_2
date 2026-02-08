class Human:
    def __init__(self, name):
        self.name = name


class Auto:
    def __init__(self, brand):
        self.brand = brand
        self.passengers = []

    def add_passenger(self, *args):
        for passenger in args:
            self.passengers.append(passenger)

    def print_passenger_names(self):
        if self.passengers:
            print(f"ames of {self.brand} passengers:")
            for passenger in self.passengers:
                print(passenger.name)
        else:
            print(f"There are no passengers in {self.brand}")


mila = Human("Mila")
oksana = Human("Oksana")
Kurulo = Human("Kurulo")
alina = Human("Alina")
oleksandr =  Human("Oleksandr")
Maks = Human("Maks")


car = Auto("Honda")

car.add_passenger(mila, oksana, alina, Kurulo,oleksandr, Maks)
car.print_passenger_names()