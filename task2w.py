class Ticket:
	def __init__(self, price):
		self.price = price
		if not isinstance(self.price, int):
			raise ValueError("Цена билета должна быть целым числом")
		elif self.price <= 0:
			raise ValueError("Цена билета неможет быть отрицательной")

	def cost(self):
		return self.price

class BalconyTicket(Ticket):
	def __init__(self, price, surcharge):
		super().__init__(price)
		self.surcharge = surcharge
		if self.surcharge <= 0:
			raise ValueError("Наценка должна быть положительной")
		elif not isinstance(surcharge, int):
			raise ValueError("Наценка должна быть целочисленной")

	def cost(self):
		return self.price + self.surcharge

class GroupTicket(Ticket):
	def __init__(self, price, count):
		super().__init__(price)
		self.count = count
		if self.count <= 0:
			raise ValueError("Количество должно быть положительным")
		elif not isinstance(count, int):
			raise ValueError("Количество должно быть целочисленным")

	def cost(self):
		return self.price * self.count

class BoxOffice:
	def __init__(self):
		self.tickets = []
		self.costs_of_tickets = []

	def add(self, ticket):
		self.tickets.append(ticket)

	def costs(self):
		for ticket in self.tickets:
			self.costs_of_tickets.append(ticket.cost())
		return self.costs_of_tickets
office = BoxOffice()
office.add(BalconyTicket(300, 50))
office.add(GroupTicket(200, 3))