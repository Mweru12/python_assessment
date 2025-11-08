value = input("Enter any value: ")

print("Raw input:", value)

if value.isdigit():
    value = int(value)
    print("Data type: int")

elif value.replace('.', '', 1).isdigit() and value.count('.') < 2:
    value = float(value)
    print("Data type: float")

else:
    print("Data type: str")
