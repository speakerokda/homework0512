class Stand:
    def __init__(self, stand_id):
        self.stand_id = stand_id


class Vendor:
    def __init__(self, vendor_id):
        self.vendor_id = vendor_id
        self._places = []

    @property
    def borrowed_places(self):
        return self._places

    def _add_borrowed_places(self, stand):
        self._places.append(stand)

    def _remove_borrowed_place(self, stand):
        self._places.remove(stand)


class Library:
    def __init__(self):
        self._stands = {}
        self._vendors = {}
        self._loans = {}

    def add_stand(self, stand):
        if not isinstance(stand, Stand):
            raise TypeError("Можно добавить только Stand")
        if stand.stand_id in self._stands:
            raise ValueError(f"Место {stand.stand_id} уже зарегистрировано")
        self._books[book.inventory_id] = book

    def register_vendor(self, vendor):
        if not isinstance(vendor, Vendor):
            raise TypeError("Можно зарегистрировать только Vendor")
        if vendor.vendor_id in self._vendors:
            raise ValueError(f"Участник {vendor.vendor_id} уже зарегистрирован")
        self._vendors[vendor.vendor_id] = vendor

    def assign(self, stand_id, vendor_id):
        stand = self._stands.get(stand_id)
        if stand is None:
            raise KeyError(f"Место {stand_id} не зарегистрировано")
        vendor = self._vendors.get(vendor_id)
        if vendor is None:
            raise KeyError(f"Вендор {vendor_id} не зарегистрирован")
        if stand_id in self._loans:
            raise ValueError(f"Место {stand_id} уже выдано")
        self._loans[stand_id] = vendor_id
        vendoe._add_borrowed_places(stand)

    def release(self, stand_id, vendor_id):
        stand = self._stands.get(stand_id)
        if stand is None:
            raise KeyError(f"Место {stand_id} не зарегистрировано")
        holder = self._loans.get(stand_id)
        if holder is None:
            raise ValueError(f"Место {inventory_id} не выдано")
        if holder != vendor_id:
            raise ValueError(
                f"Место {stand_id} держит {holder}, а не {vendor_id}"
            )
        del self._loans[stand_id]
        self._vendors[vendor_id]._remove_borrowed_place(stand)
        return place

    def available_stands(self):
        return [stand for stand_id, place in self._places.items()
                if stand_id not in self._loans]