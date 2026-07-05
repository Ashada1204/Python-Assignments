numbers = []
count = int(input("How many numbers do you want to enter? "))
for i in range(count):
    num = int(input(f"Enter integer {i + 1}: "))
    numbers.append(num)

evens = list(filter(lambda x: x % 2 == 0, numbers))
print(f"Even numbers: {evens}")
