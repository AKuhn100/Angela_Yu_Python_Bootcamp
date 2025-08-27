def add(*args):
    total = 0
    for n in args:
        total += n
    return total

print(add(1,2,3,4,5,6,7,8,9,10))

def calculate(n, **kwargs):
    n += kwargs["add"]
    n *= kwargs["multiply"]
    return n

print(calculate(2, add=3, multiply=5))

class Car:
    def __init__(self, **kwargs):
        self.make = kwargs.get("make")
        self.model = kwargs.get("model")

my_car = Car(make="Nisan")
print(my_car.make)