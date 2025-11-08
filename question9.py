colors = ["red", "green", "yellow"]
fruits = ["apple", "banana", "pear"]

count = 0

for x in colors:
    for y in fruits:
        print(f"{x} : {y}")
        count += 1

print("The number of combinations are: ", count)