def prime_checker(num):
    if num <= 1:
        return "Not Prime"
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            return "Not Prime"
    return "Prime"


def odd_even_checker(num):
    if num % 2 == 0:
        return "Even"
    else:
        return "Odd"


def factorial_checker(num):
    factorial = 1
    for i in range(1, num + 1):
        factorial *= i
    return factorial


def get_number():
    return int(input("Enter a number: "))

num = get_number()

print("\nResults:")
print("Prime check :", prime_checker(num))
print("Odd/Even    :", odd_even_checker(num))
print("Factorial   :", factorial_checker(num))
