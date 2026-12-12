class Plant:
	def __init__(self, pot_id, slots):
		self.pot_id = pot_id
		self.slots = slots

class Shelf:
	def __init__(self, capacity):
		self._capacity = capacity
		self._used_slots = 0
		self._plants = []

	@property
	def capacity(self):
		return self._capacity

	@property
	def used_slots(self):
		return self._used_slots

	def add(self, plant):
		if not isinstance(plant, Plant):
			raise TypeError("Мы не можем добавить не растение")
		if self._used_slots + plant.slots > self._capacity:
			raise ValueError("Мы не можем заполнить полку выше предела")
		elif plant.pot_id in [plant.pot_id for plant in self._plants]:
			raise ValueError("Растение с таким идентификатором уже есть")
		else:
			self._used_slots += plant.slots
			self._plants.append(plant)

	def remove(self, pot_id):
		for plant in self._plants:
			if pot_id == plant.pot_id:
				self._plants.remove(plant)
				return plant
		raise ValueError("Растения с таким ID нет на полке")


class Greenhouse:
	def __init__(self, capacity):
		self._capacity = capacity
		self.shelf = Shelf(capacity)

	def put(self, plant):
		return self.shelf.add(plant)

	def take(self, pot_id):
		return self.shelf.remove(pot_id)

house = Greenhouse(4)
mint = Plant("P1", 4)
house.put(mint)
print(house.shelf.used_slots == 4)
print(house.take("P1") is mint)


	
