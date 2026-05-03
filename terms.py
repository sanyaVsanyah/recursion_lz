from functools import lru_cache
import random
import sys

@lru_cache(maxsize=None)
def partitions(n, max_n=None):
    if max_n is None:
        max_n = n
    if n == 0:
        return [[]]
    res = []
    for i in range(min(max_n, n), 0, -1):
        for p in partitions(n - i, i):
            res.append([i] + p)
    return res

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
    n = random.randint(1, 15)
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
    result = partitions(n)
    print(f"partitions({n}) = ")
    for p in result:
        print(p)
    print(f"Total partitions: {len(result)}")
if __name__ == "__main__":
    main()