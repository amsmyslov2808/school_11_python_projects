from animal import Animal


class Lizard(Animal):
    __color: str

    def __init__(
        self, species: str, name: str, age: int, weight: int, heigth: int, color: str
    ):
        super().__init__(species, name, age, weight, heigth)
        self.__color = color

    def molting(self):
        print(
            f"Ящерица {self._name} сбросила кожу. Её цвет был {self.__color} а стал чёрный"
        )

        self.__color = "чёрный"
