from animal import Animal


class Bird(Animal):
    __time_fly: int

    def __init__(
        self, species: str, name: str, age: int, weight: int, heigth: int, time_fly: int
    ):
        super().__init__(species, name, age, weight, heigth)
        self.__time_fly = time_fly

    def fly(self):
        print(f"Птичка {self._name} может летать {self.__time_fly} минут")
