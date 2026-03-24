import random

def generate_random_number(min_val=1, max_val=100):
    return random.randint(min_val, max_val)

if __name__ == "__main__":
    print("Random Number Generator")
    print("-----------------------")

    try:
        min_val = int(input("Enter min value (default 1): ") or 1)
        max_val = int(input("Enter max value (default 100): ") or 100)

        if min_val >= max_val:
            print("Error: min must be less than max.")
        else:
            result = generate_random_number(min_val, max_val)
            print(f"Random number: {result}")
    except ValueError:
        print("Error: please enter valid integers.")
