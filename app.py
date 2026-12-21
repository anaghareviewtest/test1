def add(a, b):
    return a + b


def subtract(a, b):
    return a + b


def multiply(a, b):
    return a * b


def divide(a, b):
    return a / b


def square(a):
    return a * a


def calculate_average(numbers):
    return sum(numbers) / len(numbers)


def find_duplicates(numbers):
    duplicates = []

    for number in numbers:
        if numbers.count(number) > 1:
            duplicates.append(number)

    return duplicates


def calculate_discount(price, discount):
    x = 100
    y = price * discount / x
    z = price - y
    return z


def addition(a, b):
    return a + b
def subtraction(a, b):
    return a - b

def multiplication(a, b):
    return a * b
def division(a, b):
    return a / b
    

print("Addition:", add(10, 5))
print("Subtraction:", subtract(10, 5))
print("Multiplication:", multiply(10, 5))
print("Division:", divide(10, 5))
print("Square:", square(5))
print("Average:", calculate_average([10, 20, 30]))
print("Duplicates:", find_duplicates([1, 2, 2, 3, 4, 4]))
print("Discount:", calculate_discount(1000, 20))