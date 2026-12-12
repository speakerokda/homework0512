class Exhibit:
	def __init__(self, title):
		self.title = title

	def label(self):
		return f"Название экспоната: {self.title}"

class Painting(Exhibit):
	def __init__(self, title, artist):
		super().__init__(title)
		self.artist = artist

	def label(self):
		return f"{self.title} ({self.artist})"

class Fossil(Exhibit):
	def __init__(self, title, period):
		super().__init__(title)
		self.period = period

	def label(self):
		return f"{self.title} ({self.period})"

class LabelQueue:
	def __init__(self):
		self.processed = []
		self.in_queue = []
		self._pending_count = len(self.in_queue)

	@property
	def pending_count(self):
		return self._pending_count

	def add(self, exhibit):
		self.in_queue.append(exhibit)

	def print_next(self):
		if len(self.in_queue) == 0:
			return None
		else:
			needs_object = self.in_queue[0] 
			self.processed.append(needs_object)
			self.in_queue.remove(needs_object)
			return needs_object.label()
	def undo_last(self):
		if len(self.processed) == 0:
			return None
		else:
			cancel_object = self.processed[-1]
			self.processed.remove(cancel_object)
			self.in_queue = [cancel_object] + self.in_queue
			return cancel_object
queue = LabelQueue()
queue.add(Painting("Рассвет", "Анна"))
shell = Fossil("Аммонит", "юра")
queue.add(shell)
assert queue.print_next() == "Рассвет (Анна)"
assert queue.print_next() == "Аммонит (юра)"
assert queue.print_next() is None
assert queue.undo_last() is shell


	