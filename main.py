import math

def rootfactorial(x):
    if not type(x) is int:
        raise TypeError("the input is not a integer")
    elif x < 0:
        raise ValueError("x must be positive (could be 0)")
    elif x >= 20:
        raise ValueError("x must be less than 20")
    else:
        x = (math.factorial(x))**0.5
        print(f"the root of the factorial of x is {x}")

x = 1.0
rootfactorial(x)