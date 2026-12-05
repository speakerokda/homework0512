class Point:
    def __init__(self, x: int, y: int):
        self.x = x
        self.y = y

    def move(self, value_x, value_y):
        self.x = self.x + value_x
        self.y = self.y + value_y

    def __str__(self):
        return f"Point({self.x}, {self.y})"


    

class Line(Point):
    def __init__(self, entrypoint: Point, endpoint: Point):
        self.entrypoint = entrypoint
        self.endpoint = endpoint
        if type(entrypoint) != Point or type(endpoint) != Point:
            raise KeyError('Вы передаете не точку')

    def length(self):
        return ((self.endpoint.x - self.entrypoint.x) ** 2 + (self.endpoint.y - self.entrypoint.y) ** 2) ** 0.5

    def __str__(self):
        return f"Line({self.entrypoint}, {self.endpoint})"

    def move(self, dx, dy):
        self.entrypoint.move(dx, dy)
        self.endpoint.move(dx, dy)




start = Point(0, 0)
end = Point(3, 4)
line = Line(start, end)
print(line)
print(line.length())
line.move(1, 1)
print(start)
print(line.length())