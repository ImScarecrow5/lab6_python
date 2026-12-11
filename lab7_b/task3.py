from math import sqrt

class UniversalValue:
    def __init__(self, value):
        self.value = value

    def __add__(self, other):
        if isinstance(self.value, (int, float)) and isinstance(other.value, (int, float)):
            return UniversalValue(self.value + other.value)

        if isinstance(self.value, str) and isinstance(other.value, str):
            return UniversalValue(self.value + other.value)

        if isinstance(self.value, list) and isinstance(other.value, list):
            return UniversalValue(self.value + other.value)

        raise TypeError("Нельзя сложить значения разных типов")

    def __sub__(self, other):
        if isinstance(self.value, (int, float)) and isinstance(other.value, (int, float)):
            return UniversalValue(self.value - other.value)

        if isinstance(self.value, str) and isinstance(other.value, str):
            return UniversalValue(self.value.replace(other.value, "", 1))

        if isinstance(self.value, list) and isinstance(other.value, list):
            result = self.value.copy()

            for item in other.value:
                if item in result:
                    result.remove(item)

            return UniversalValue(result)

        raise TypeError("Нельзя вычесть значения разных типов")

    def __mul__(self, other):
        if isinstance(self.value, (int, float)) and isinstance(other.value, (int, float)):
            return UniversalValue(self.value * other.value)

        if isinstance(self.value, str) and isinstance(other.value, int):
            return UniversalValue(self.value * other.value)

        if isinstance(self.value, list) and isinstance(other.value, int):
            return UniversalValue(self.value * other.value)

        raise TypeError("Неподходящие типы для умножения")


class Vector:
    def __init__(self, values):
        self.values = list(values)

    def length(self):
        return sqrt(sum(value ** 2 for value in self.values))

    def __lt__(self, other):
        if not isinstance(other, Vector):
            return NotImplemented
        return self.length() < other.length()

    def __gt__(self, other):
        if not isinstance(other, Vector):
            return NotImplemented
        return self.length() > other.length()


print("Работа с числами:")
print("Сложение:", (UniversalValue(10) + UniversalValue(5)).value)
print("Вычитание:", (UniversalValue(10) - UniversalValue(5)).value)
print("Умножение:", (UniversalValue(10) * UniversalValue(5)).value)

print("\nРабота со строками:")
print("Сложение:", (UniversalValue("Привет, ") + UniversalValue("мир")).value)
print("Вычитание:", (UniversalValue("Python") - UniversalValue("Py")).value)
print("Умножение:", (UniversalValue("ha") * UniversalValue(3)).value)

print("\nРабота со списками:")
print("Сложение:", (UniversalValue([1, 2]) + UniversalValue([3, 4])).value)
print("Вычитание:", (UniversalValue([1, 2, 3]) - UniversalValue([2])).value)
print("Умножение:", (UniversalValue([1, 2]) * UniversalValue(3)).value)

vector1 = Vector([3, 4])
vector2 = Vector([1, 2, 2])

print("\nПервый вектор:")
print(vector1.values)
print("Длина первого вектора:", vector1.length())

print("\nВторой вектор:")
print(vector2.values)
print("Длина второго вектора:", vector2.length())

print("\nСравнение векторов:")

if vector1 > vector2:
    print("Первый вектор длиннее второго")

if vector1 < vector2:
    print("Первый вектор короче второго")