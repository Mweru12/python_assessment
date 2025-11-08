age = int(input("Enter your age: "))

if age > 18:
    print("Access granted - you receive a complimentary drink!")
elif 16 <= age <= 18:
    print("Access granted - enjoy a juice pack!")
elif age < 16:
    print("Access denied - you're too young!")
