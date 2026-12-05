class Rectangle:

    def __init__(self, first_side, second_side):
        self.first_side = first_side
        self.second_side = second_side

        if first_side <= 0 or second_side <= 0:
            raise ValueError('Такой длины стороны прямоугольника не может быть')

    def __str__(self):
        return f"Прямоугольник {self.first_side}x{self.second_side}"

    def area(self):
        return self.second_side * self.first_side

    def perimeter(self):
        return 2 * self.second_side + 2 * self.first_side

    def scale(self, factor):
        if factor <= 0:
            raise ValueError('Мы не можем превратить сторону в отрицательное число или 0')
        self.first_side = self.first_side * 2
        self.second_side = self.second_side * 2
    

rect = Rectangle(3, 4)
print(rect.area())
print(rect.perimeter())
rect.scale(2)
print(rect)
print(rect.area())