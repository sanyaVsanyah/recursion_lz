from functools import lru_cache
import random
import sys

@lru_cache(maxsize=None)
def gcd(a, b):
    if b == 0:
        return a
    return gcd(b, a % b)

def from_keyboard():
    print("Input from keyboard:")
    user_input = input("Enter a and b (space separated): ").strip()
    if user_input == '0':
        print("Exit")
        sys.exit(0)
    vallues = user_input.split()
    if len(vallues) != 2:
        print("Error: need 2 numbers")
        sys.exit(0)
    return int(vallues[0]), int(vallues[1])

def from_file():
    filename = input("Enter filename: ").strip()
    try:
        with open(filename, 'r') as f:
            line = f.readline().strip()
        vallues = line.split()
        if len(vallues) != 2:
            print("Error: file must contain 2 numbers")
            sys.exit(0)
        return int(vallues[0]), int(vallues[1])
    except FileNotFoundError:
        print(f"Error: file '{filename}' not found")
        sys.exit(0)

def from_random():
    a = random.randint(1, 1000)
    b = random.randint(1, 1000)
    print(f"Generated: a = {a}, b = {b}")
    return a, b

def main():
    print("Choose input method:")
    print("1 - Keyboard")
    print("2 - File")
    print("3 - Random")
    print("0 - Exit")
    choice = input("Your choice: ").strip()
    if choice == '0':
        print("Exit")
        sys.exit(0)
    elif choice == '1':
        a, b = from_keyboard()
    elif choice == '2':
        a, b = from_file()
    elif choice == '3':
        a, b = from_random()
    else:
        print("Error: invalid choice")
        sys.exit(0)
    result = gcd(a, b)
    print(f"gcd({a}, {b}) = {result}")

if __name__ == "__main__":
    main()