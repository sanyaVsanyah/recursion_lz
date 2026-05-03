from functools import lru_cache
import random
import sys

@lru_cache(maxsize=None)
def sum_div(num, i=1):
    if i > num // 2:
        return 0
    if num % i == 0:
        return i + sum_div(num, i + 1)
    return sum_div(num, i + 1)

def is_perfect(num):
    return num > 1 and sum_div(num) == num

def from_keyboard():
    print("Input from keyboard:")
    user_input = input("Enter number: ").strip()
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
    num = random.randint(1, 10000)
    print(f"Generated: num = {num}")
    return num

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
        num = from_keyboard()
    elif choice == '2':
        num = from_file()
    elif choice == '3':
        num = from_random()
    else:
        print("Error: invalid choice")
        sys.exit(0)
    result = is_perfect(num)
    print(f"is_perfect_number({num}) = {result}")
    if result:
        divisors = []
        for i in range(1, num):
            if num % i == 0:
                divisors.append(i)
        print(f"Divisors: {divisors}")
        print(f"Sum: {sum(divisors)}")

if __name__ == "__main__":
    main()