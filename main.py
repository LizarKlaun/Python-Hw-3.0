from math import gcd
from datetime import datetime, timedelta


# ─────────────── 1. Число ───────────────
class Value:
    def __init__(self, num):
        self.num = num

    def __str__(self):
        return f"{self.num}"

    def _get(self, other):
        return other.num if isinstance(other, Value) else other

    def __add__(self, other):
        return Value(self.num + self._get(other))

    def __sub__(self, other):
        return Value(self.num - self._get(other))

    def __mul__(self, other):
        return Value(self.num * self._get(other))

    def __truediv__(self, other):
        other_val = self._get(other)
        if other_val == 0:
            raise ZeroDivisionError("Не можна ділити на 0")
        return Value(self.num / other_val)


# ─────────────── 2. Дріб ───────────────
class Rational:
    def __init__(self, top, bottom):
        if bottom == 0:
            raise ValueError("Знаменник = 0")

        g = gcd(top, bottom)
        self.top = top // g
        self.bottom = bottom // g

    def __str__(self):
        return f"{self.top}/{self.bottom}"

    def _convert(self, other):
        return other if isinstance(other, Rational) else Rational(other, 1)

    def __add__(self, other):
        other = self._convert(other)
        return Rational(
            self.top * other.bottom + other.top * self.bottom,
            self.bottom * other.bottom
        )

    def __sub__(self, other):
        other = self._convert(other)
        return Rational(
            self.top * other.bottom - other.top * self.bottom,
            self.bottom * other.bottom
        )

    def __mul__(self, other):
        other = self._convert(other)
        return Rational(self.top * other.top, self.bottom * other.bottom)

    def __truediv__(self, other):
        other = self._convert(other)
        return Rational(self.top * other.bottom, self.bottom * other.top)


# ─────────────── 3. Бібліотека ───────────────
class BookHouse:
    def __init__(self, title, place, amount):
        self.title = title
        self.place = place
        self.amount = amount

    def __str__(self):
        return f"{self.title} ({self.amount} книг)"

    def __add__(self, val):
        return BookHouse(self.title, self.place, self.amount + val)

    def __sub__(self, val):
        return BookHouse(self.title, self.place, self.amount - val)

    def __iadd__(self, val):
        self.amount += val
        return self

    def __isub__(self, val):
        self.amount -= val
        return self

    def __lt__(self, other):
        return self.amount < other.amount

    def __gt__(self, other):
        return self.amount > other.amount

    def __eq__(self, other):
        return self.amount == other.amount


# ─────────────── 4. Дата ───────────────
class MyDate:
    def __init__(self, d, m, y):
        self.date = datetime(y, m, d)

    def __str__(self):
        return self.date.strftime("%d-%m-%Y")

    def __sub__(self, other):
        if isinstance(other, MyDate):
            return abs((self.date - other.date).days)
        elif isinstance(other, int):
            new = self.date - timedelta(days=other)
            return MyDate(new.day, new.month, new.year)

    def __add__(self, days):
        new = self.date + timedelta(days=days)
        return MyDate(new.day, new.month, new.year)


# ─────────────── Тест ───────────────
if __name__ == "__main__":
    a = Value(10)
    print(a + 5)

    f1 = Rational(1, 2)
    f2 = Rational(1, 4)
    print(f1 + f2)

    lib = BookHouse("Library", "Odesa", 100)
    lib += 50
    print(lib)

    d1 = MyDate(1, 1, 2024)
    d2 = MyDate(10, 1, 2024)
    print(d2 - d1)