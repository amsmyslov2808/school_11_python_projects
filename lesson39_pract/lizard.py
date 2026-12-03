# Импортируем Animal, чтобы использовать общие данные и метод print_info.
from animal import Animal


# Lizard расширяет класс Animal и хранит свойство, специфичное для ящерицы, — цвет.
class Lizard(Animal):
    # Из-за двойного подчёркивания Python хранит это поле под именем _Lizard__color.
    __color: str

    def __init__(
        self, species: str, name: str, age: int, weight: int, heigth: int, color: str
    ):
        # Передаём общие параметры конструктору Animal, а цвет сохраняем в Lizard.
        super().__init__(species, name, age, weight, heigth)
        self.__color = color

    # Метод моделирует линьку. Сначала он выводит сообщение с текущим цветом.
    def molting(self):
        print(
            f"Ящерица {self._name} сбросила кожу. Её цвет был {self.__color} а стал чёрный"
        )

        # После сообщения записываем новый цвет. Следующий вызов увидит уже чёрный цвет.
        self.__color = "чёрный"

    # Lizard реализует тот же обязательный метод, но выводит звук «шпишпи».
    def make_sound(self):
        print(f"{self._name} делает шпишпи")
