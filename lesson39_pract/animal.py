class Animal:
    _species: str
    _name: str
    _age: int
    _weight: int
    _heigth: int

    def __init__(self, species: str, name: str, age: int, weight: int, heigth: int):
        self._species = species
        self._name = name
        self._age = age
        self._weight = weight
        self._heigth = heigth

    def print_info(self):
        print(f"Вид: {self._species}")
        print(f"Кличка: {self._name}")
        print(f"Возраст: {self._age} лет")
        print(f"Вес: {self._weight} кг")
        print(f"Рост: {self._heigth} см")
