"""
Prime Number Checker

This module provides functionality to check if a given number is a prime number.
"""

def is_prime(n):
    """
    Check if the number n is a prime number.

    Parameters:
    n (int): The number to check.

    Returns:
    bool: True if n is prime, False otherwise.
    """
    if n <= 1:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for i in range(3, int(n**0.5) + 1, 2):
        if n % i == 0:
            return False
    return True


def is_valid_integer(input_value):
    """
    Check if the input value is a valid integer.

    Parameters:
    input_value: The value to check.

    Returns:
    bool: True if input_value is a valid integer, False otherwise.
    """
    try:
        int(input_value)
        return True
    except (ValueError, TypeError):
        return False


def main():
    """
    Main function to run the prime checker program.
    """
    while True:
        user_input = input("Enter a number to check if it is prime (or 'exit' to quit): ")
        if user_input.lower() == 'exit':
            print("Exiting the program.")
            break
        if is_valid_integer(user_input):
            number = int(user_input)
            if is_prime(number):
                print(f"{number} is a prime number.")
            else:
                print(f"{number} is not a prime number.")
        else:
            print("Invalid input. Please enter a valid integer.")


if __name__ == '__main__':
    main()