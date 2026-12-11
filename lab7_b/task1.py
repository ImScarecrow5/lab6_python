class Product:
    def __init__(self, name, quantity, description, price):
        self.name = name
        self.quantity = quantity
        self.description = description
        self.price = price

    @property
    def price(self):
        return self.__price

    @price.setter
    def price(self, value):
        if value < 0:
            raise ValueError("Цена не может быть отрицательной")
        self.__price = value

    def __str__(self):
        return (
            f"Название: {self.name}, "
            f"Количество: {self.quantity}, "
            f"Описание: {self.description}, "
            f"Цена: {self.price}"
        )


class Warehouse:
    def __init__(self, address):
        self.address = address
        self.__products = []

    def show_products(self):
        print("Адрес склада:", self.address)

        if not self.__products:
            print("Склад пуст.")
            return

        for product in self.__products:
            print(product)

    def find_product(self, name):
        for product in self.__products:
            if product.name.lower() == name.lower():
                return product
        return None

    def add_product(self, product):
        if self.find_product(product.name) is not None:
            return False

        self.__products.append(product)
        return True

    def remove_product(self, name):
        product = self.find_product(name)

        if product is None:
            return False

        self.__products.remove(product)
        return True

    def change_quantity(self, name, quantity):
        product = self.find_product(name)

        if product is None:
            return False

        if quantity < 0:
            raise ValueError("Количество не может быть отрицательным")

        product.quantity = quantity
        return True


address = input("Введите адрес склада: ")
warehouse = Warehouse(address)

while True:
    print("\nМеню склада")
    print("1) Просмотр товаров")
    print("2) Поиск товара")
    print("3) Добавление товара")
    print("4) Удаление товара")
    print("5) Изменение количества товара")
    print("0) Выход")

    choice = input("Выберите действие: ")

    if choice == "1":
        warehouse.show_products()

    elif choice == "2":
        name = input("Введите название товара: ")
        product = warehouse.find_product(name)

        if product is not None:
            print(product)
        else:
            print("Товар не найден")

    elif choice == "3":
        name = input("Название товара: ")

        try:
            quantity = int(input("Количество: "))
            description = input("Описание: ")
            price = float(input("Цена: "))

            product = Product(name, quantity, description, price)

            if warehouse.add_product(product):
                print("Товар добавлен")
            else:
                print("Такой товар уже есть")

        except ValueError as error:
            print("Ошибка:", error)

    elif choice == "4":
        name = input("Введите название товара: ")

        if warehouse.remove_product(name):
            print("Товар удалён")
        else:
            print("Товар не найден")

    elif choice == "5":
        name = input("Введите название товара: ")

        try:
            quantity = int(input("Введите новое количество: "))

            if warehouse.change_quantity(name, quantity):
                print("Количество изменено")
            else:
                print("Товар не найден")

        except ValueError as error:
            print("Ошибка:", error)

    elif choice == "0":
        print("Программа завершена")
        break

    else:
        print("Неверный пункт")