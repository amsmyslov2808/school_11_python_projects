from animal import Animal


# Зоопарк хранит сведения о себе и список объектов класса Animal.
class Zoo:
    __name: str
    __city: str
    __work_time: str
    __animals: list[Animal]  # Подсказка: в списке хранятся объекты Animal.

    def __init__(self, name: str, city: str, work_time: str):
        self.__name = name
        self.__city = city
        self.__work_time = work_time

        # У каждого нового зоопарка свой пустой список животных.
        self.__animals = []

    # Метод принимает уже созданный объект Animal и добавляет его в конец списка.
    def add_new_animal(self, animal: Animal):
        self.__animals.append(animal)

    def print_info(self):
        print(f"Зоопарк '{self.__name}'")
        print(f"Город: '{self.__city}'")
        print(f"Часы работы: '{self.__work_time}'")
        # len возвращает текущее количество элементов в списке.
        print(f"Количество животных: {len(self.__animals)}")

        print()
        print("Животные:")
        print()

        # Перед выводом каждого животного увеличиваем счётчик, поэтому номера идут с 1.
        number_animal = 0

        # Цикл по очереди берёт из списка каждый объект Animal.
        for animal in self.__animals:
            number_animal += 1
            print(f"Животное № {number_animal}")

            # Зоопарк поручает самому животному вывести его данные.
            animal.print_info()

            print("=============")
            print()
