class ClockTime:
    def __init__(self, hours, minutes):
        self.hours = hours
        self.minutes = minutes

    @staticmethod
    def is_valid(hours, minutes):
        if (0 <= hours <= 23) and (0 <= minutes <= 59):
            return True
        else:
            return False

    def add_minutes(self, amount):
        if amount < 0:
            raise ValueError("Нельзя сдвигать время назад")
        else:
            self.minutes += amount
            if self.minutes >= 60:
                self.hours += (self.minutes // 60)
                self.minutes = self.minutes % 60
                if self.hours >= 24:
                    self.hours = self.hours % 24

    def to_string(self):
        if 0 <= self.hours <= 9:
           self.hours = f"0{self.hours}"
        if 0 <= self.minutes <= 9:
           self.minutes = f"0{self.minutes}"
        return f"{self.hours}:{self.minutes}"                 
print(ClockTime.is_valid(23, 50))
print(ClockTime.is_valid(24, 0))
time = ClockTime(23, 50)
time.add_minutes(670)
print(time.to_string())