# Name: Raj Jaiswal
# Roll Number: 11091
# Unit: 2
# Question Number: 2.2

operations_count = 0  # Global variable


def fibonacci(n):
    if n <= 0:
        return []
    if n == 1:
        return [0]
    sequence = fibonacci(n - 1)
    next_value = 1 if len(sequence) == 1 else sequence[-1] + sequence[-2]
    return sequence + [next_value]


def factorial(n):
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers.")
    return 1 if n <= 1 else n * factorial(n - 1)


def recursive_sum(values):
    return 0 if not values else values[0] + recursive_sum(values[1:])


def binary_search(values, target, low=0, high=None):
    if high is None:
        high = len(values) - 1
    if low > high:
        return -1
    mid = (low + high) // 2
    if values[mid] == target:
        return mid
    if target < values[mid]:
        return binary_search(values, target, low, mid - 1)
    return binary_search(values, target, mid + 1, high)


def greet(name="Student"):
    global operations_count
    operations_count += 1
    return f"Hello, {name}!"


def show_profile(name, course):
    global operations_count
    operations_count += 1
    return f"{name} is studying {course}."


def main():
    global operations_count
    while True:
        print("\n1 Fibonacci  2 Factorial  3 Recursive list sum")
        print("4 Binary search  5 Scope/default/keyword demo  6 Data pipeline  0 Exit")
        choice = input("Choose: ")

        if choice == "1":
            n = int(input("How many terms? "))
            print(fibonacci(n))
            operations_count += 1
        elif choice == "2":
            n = int(input("Enter a non-negative integer: "))
            print("Factorial:", factorial(n))
            operations_count += 1
        elif choice == "3":
            values = list(map(int, input("Enter numbers separated by spaces: ").split()))
            print("Recursive sum:", recursive_sum(values))
            operations_count += 1
        elif choice == "4":
            values = sorted(map(int, input("Enter numbers separated by spaces: ").split()))
            target = int(input("Target: "))
            print("Sorted list:", values)
            print("Index:", binary_search(values, target))
            operations_count += 1
        elif choice == "5":
            print(greet())
            print(greet(name=input("Name: ")))
            print(show_profile(course="Python", name=input("Student name: ")))
            print("Operations executed:", operations_count)
        elif choice == "6":
            values = list(map(float, input("Enter numbers separated by spaces: ").split()))
            clean = list(filter(lambda x: x >= 0, values))
            evens = list(filter(lambda x: x % 2 == 0, clean))
            transformed = list(map(lambda x: round((x * 0.90) ** 2, 2), evens))
            print("After removing negatives:", clean)
            print("Even values:", evens)
            print("Discounted then squared values:", transformed)
            operations_count += 1
        elif choice == "0":
            print("Goodbye. Total operations:", operations_count)
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
