password = "secure123"

user_password = input("Enter your password: ").strip().lower()

while user_password != "secure123":
    user_password = input("Incorrect password. Try again: ")

if user_password == "secure123":
    print("Access granted!")