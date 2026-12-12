class Lift:
	def __init__(self, height):
		self._height = height

		if not(0 <= height <= 300):
			raise ValueError("Высота не может быть не в диапазоне от 0 до 390 вкл")

	@property
	def height(self):
		return self._height
	@height.setter
	def height(self, value):
		if not isinstance(value, int):
			raise TypeError("Мы не можем работать не с целым числом для высоты")
		elif not(0 <= value <= 300):
			raise ValueError("Мы не можем сдвигом выходить из диапазона")
		self._height = value
	def move(self, delta):
		self.height = self.height + delta
lift = Lift(280)
lift.move(20)
print(lift.height)
lift.height = 40
lift.move(-40)
print(lift.height)