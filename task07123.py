class Item:
    def __init__(self, item_id, name, weight):
        if not isinstance(weight, (int, float)) or isinstance(weight, bool):
            raise TypeError("Вес должен быть числом")
        if weight <= 0:
            raise ValueError("Вес предмета должен быть положительным")
        self.item_id = item_id
        self.name = name
        self.weight = weight


class Inventory:
    def __init__(self, capacity):
        self.capacity = capacity
        self.items = []

    def total_weight(self):
        return sum(item.weight for item in self.items)

    def add(self, item):
        if not isinstance(item, Item):
            raise TypeError("Можно добавить только предмет")
        if any(i.item_id == item.item_id for i in self.items):
            raise ValueError("Предмет этого типа уже есть в рюкзаке")
        if self.total_weight() + item.weight > self.capacity:
            raise ValueError("Недостаточно места в рюкзаке")
        self.items.append(item)

    def remove(self, item_id):
        for i, item in enumerate(self.items):
            if item.item_id == item_id:
                return self.items.pop(i)
        raise KeyError(f"Предмет {item_id} не найден")


class Hero:
    def __init__(self, name, capacity):
        self.name = name
        self.inventory = Inventory(capacity)

    def pick_up(self, item):
        self.inventory.add(item)

    def drop(self, item_id):
        return self.inventory.remove(item_id)


hero = Hero("Следопыт", 10)
rope = Item("I1", "Верёвка", 3)
hero.pick_up(rope)
print(hero.inventory.total_weight())
dropped_item = hero.drop("I1")               
print(hero.inventory.total_weight())