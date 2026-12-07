class Animal:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        if self.age < 0:
            raise ValueError("Животнмоу не может быть отрицательное кол-во лет")
    def speak(self):
        return f"Звук животного"

class Cat(Animal):
    def __init__(self, name, age, color):
        super().__init__(name, age)
        self.color = color

    def speak(self):
        return "Мяу"

class Dog(Animal):
    def __init__(self, name, age, breed):
        super().__init__(name, age)
        self.breed = breed

    def speak(self):
        return "Гав"

class Zoo:
    def __init__(self):
        self._animals = []

    def add_animal(self, animal):
        if not isinstance(animal, Animal):
            raise TypeError("В зоопарк можно добавлять только Animal")
        self._animals.append(animal)

    def voices(self):
        return [animal.speak() for animal in self._animals]

zoo = Zoo()
zoo.add_animal(Cat("Мурка", 2, "рыжий"))
zoo.add_animal(Dog("Шарик", 4, "дворняга"))
zoo.add_animal(Dog("Барбос", 1, "овчарка"))
zoo.add_animal(Dog("Снежок", 5, "белый"))
print(zoo.voices())