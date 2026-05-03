from functools import lru_cache
import random
import sys

@lru_cache(maxsize=None)
def pascal_row(n):
    if n == 0:
        return [1]
    prev = pascal_row(n - 1)
    cur = [1]
    for i in range(1, len(prev)):
        cur.append(prev[i-1] + prev[i])
    cur.append(1)
    return cur

def pascal_triangle(n):
    return [pascal_row(i) for i in range(n)]

def from_keyboard():
    print("Input from keyboard:")
    user_input = input("Enter n: ").strip()
    if user_input == '0':
        print("Exit")
        sys.exit(0)
    return int(user_input)

def from_file():
    filename = input("Enter filename: ").strip()
    try:
        with open(filename, 'r') as f:
            line = f.readline().strip()
        return int(line)
    except FileNotFoundError:
        print(f"Error: file '{filename}' not found")
        sys.exit(0)

def from_random():
    n = random.randint(1, 10)
    print(f"Generated: n = {n}")
    return n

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
        n = from_keyboard()
    elif choice == '2':
        n = from_file()
    elif choice == '3':
        n = from_random()
    else:
        print("Error: invalid choice")
        sys.exit(0)
    if n <= 0:
        print("Error: n must be > 0")
        sys.exit(0)
    triangle = pascal_triangle(n)
    print(f"pascal_triangle({n}) = ")
    for row in triangle:
        print(row)

if __name__ == "__main__":
    main()