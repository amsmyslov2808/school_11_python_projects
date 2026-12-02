# Класс описывает, какие данные и методы есть у животного.
# Каждый вызов Animal(...) создаёт отдельный объект со своими данными.
class Animal:
    # str и int — подсказки типов: строка и целое число.
    # Два подчёркивания в начале имени обозначают внутренние атрибуты класса.
    __species: str
    __name: str
    __age: int
    __weight: int
    __heigth: int

    # Python вызывает __init__ при создании объекта.
    # self — сам объект, в котором мы сохраняем переданные значения.
    def __init__(self, species: str, name: str, age: int, weight: int, heigth):
        self.__species = species
        self.__name = name
        self.__age = age
        self.__weight = weight
        self.__heigth = heigth

    # Метод выводит данные того животного, у которого его вызвали.
    # В f-строке значение из фигурных скобок подставляется в текст.
    def print_info(self):
        print(f"Вид: {self.__species}")
        print(f"Кличка: {self.__name}")
        print(f"Возраст: {self.__age} лет")
        print(f"Вес: {self.__weight} кг")
        print(f"Рост: {self.__heigth} см")
