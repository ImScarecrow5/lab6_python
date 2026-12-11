class Transport:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year

    def get_info(self):
        return f"Марка: {self.brand}, модель: {self.model}, год выпуска: {self.year}"

    def move(self):
        return "Транспортное средство"


class Car(Transport):
    def __init__(self, brand, model, year, fuel_type):
        super().__init__(brand, model, year)
        self.fuel_type = fuel_type

    def get_info(self):
        return super().get_info() + f", тип топлива: {self.fuel_type}"

    def move(self):
        return super().move() + " Автомобиль едет по дороге"


class Bicycle(Transport):
    def __init__(self, brand, model, year, gears):
        super().__init__(brand, model, year)
        self.gears = gears

    def get_info(self):
        return super().get_info() + f", количество передач: {self.gears}"

    def move(self):
        return super().move() + " Велосипед движется с помощью педалей"


car = Car("Toyota", "Camry", 2022, "Бензин")
bicycle = Bicycle("Stels", "Navigator", 2023, 21)

print("Автомобиль:")
print(car.get_info())
print(car.move())

print("\nВелосипед:")
print(bicycle.get_info())
print(bicycle.move())