# Name: Raj Jaiswal
# Roll Number: 11091
# Unit: 2
# Question Number: 2.3

import math

history = []


class NegativeSqrtError(Exception):
    """Raised when square root of a negative number is requested."""


def calculate():
    print("\n1 Add  2 Subtract  3 Multiply  4 Divide")
    print("5 Power  6 Square root  7 Logarithm  8 Sine (degrees)")
    choice = input("Choose operation: ")

    try:
        if choice in {"1", "2", "3", "4", "5"}:
            a = float(input("First number: "))
            b = float(input("Second number: "))
            if choice == "1":
                result = a + b
                expression = f"{a} + {b}"
            elif choice == "2":
                result = a - b
                expression = f"{a} - {b}"
            elif choice == "3":
                result = a * b
                expression = f"{a} * {b}"
            elif choice == "4":
                result = a / b
                expression = f"{a} / {b}"
            else:
                result = a ** b
                expression = f"{a} ** {b}"
        elif choice == "6":
            a = float(input("Number: "))
            if a < 0:
                raise NegativeSqrtError("Cannot calculate real square root of a negative number.")
            result = math.sqrt(a)
            expression = f"sqrt({a})"
        elif choice == "7":
            a = float(input("Number (must be positive): "))
            result = math.log(a)
            expression = f"log({a})"
        elif choice == "8":
            a = float(input("Angle in degrees: "))
            result = math.sin(math.radians(a))
            expression = f"sin({a} degrees)"
        else:
            print("Invalid operation.")
            return

        if not math.isfinite(result):
            raise OverflowError("Result is too large or not finite.")

    except ValueError as error:
        print("Input error:", error)
    except ZeroDivisionError:
        print("Error: Division by zero is not allowed.")
    except OverflowError as error:
        print("Overflow error:", error)
    except NegativeSqrtError as error:
        print("Calculation error:", error)
    except Exception as error:
        print("Unexpected error:", error)
    else:
        print("Result:", result)
        history.append((expression, result))
    finally:
        print("Audit: calculation attempt completed.")


while True:
    calculate()
    again = input("\nAnother calculation? (y/n): ").lower()
    if again != "y":
        break

print("\nValid calculation history:")
for expression, result in history:
    print(f"{expression} = {result}")
