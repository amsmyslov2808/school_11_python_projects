# ABC позволяет объявить абстрактный класс, а abstractmethod отмечает обязательный метод.
from abc import ABC, abstractmethod


# Animal хранит данные, общие для всех животных. Экземпляры создаются через его подклассы.
class Animal(ABC):
    # Один знак подчёркивания обозначает поля для использования внутри класса и его наследников.
    # Аннотации str и int описывают ожидаемые типы. Сами значения записываются в __init__.
    _species: str
    _name: str
    _age: int
    _weight: int
    _heigth: int

    # self обозначает создаваемый объект. У каждой птицы или ящерицы свой набор значений.
    # species — вид, name — кличка, age — возраст в годах, weight — вес в килограммах.
    # Параметр heigth хранит размер в сантиметрах.
    def __init__(self, species: str, name: str, age: int, weight: int, heigth: int):
        self._species = species
        self._name = name
        self._age = age
        self._weight = weight
        self._heigth = heigth

    # Этот метод доступен и птицам, и ящерицам благодаря наследованию.
    # В f-строках Python подставляет значения полей вместо выражений в фигурных скобках.
    def print_info(self):
        print(f"Вид: {self._species}")
        print(f"Кличка: {self._name}")
        print(f"Возраст: {self._age} лет")
        print(f"Вес: {self._weight} кг")
        print(f"Рост: {self._heigth} см")

    # Подкласс должен реализовать make_sound, чтобы из него можно было создавать объекты.
    # pass оставляет тело абстрактного метода пустым.
    @abstractmethod
    def make_sound(self):
        pass
