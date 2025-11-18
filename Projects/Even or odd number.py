
def check_even_odd():
    while True:
        try:
            num = int(input("Enter an integer: "))
            if num % 2 == 0:
                print(f"{num} is even.")
            else:
                print(f"{num} is odd.")
            break
        except ValueError:
            print("Error: Invalid input. Please enter an integer.")

check_even_odd()
