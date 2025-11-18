
# Define the correct username and password
correct_username = "admin"
correct_password = "password123"

# Initialize the attempt counter
attempts = 0
max_attempts = 3

while attempts < max_attempts:
    # Get user input
    username = input("Enter your username: ")
    password = input("Enter your password: ")

    # Check if the credentials are correct
    if username == correct_username and password == correct_password:
        print("Login successful!")
        break
    else:
        attempts += 1
        print(f"Incorrect username or password. You have {max_attempts - attempts} attempts left.")

    # Check if the maximum attempts have been reached
    if attempts == max_attempts:
        print("Maximum attempts reached. Account locked.")