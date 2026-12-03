# Импортируем общий класс, чтобы унаследовать его поля и методы.
from animal import Animal


# Bird добавляет к данным животного продолжительность полёта в минутах.
class Bird(Animal):
    # Двойное подчёркивание заставляет Python внутренне переименовать поле в _Bird__time_fly.
    __time_fly: int

    def __init__(
        self, species: str, name: str, age: int, weight: int, heigth: int, time_fly: int
    ):
        # Конструктор Animal записывает общие данные в тот же объект Bird.
        super().__init__(species, name, age, weight, heigth)
        # Затем сохраняем параметр, который есть только у птицы.
        self.__time_fly = time_fly

    # Метод выводит кличку из Animal и продолжительность полёта из Bird.
    def fly(self):
        print(f"Птичка {self._name} может летать {self.__time_fly} минут")

    # Реализация обязательного метода Animal. Здесь звук птицы задан строкой «хрхр».
    def make_sound(self):
        print(f"{self._name} делает хрхр")
