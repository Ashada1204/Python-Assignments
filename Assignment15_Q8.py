numbers = []
count = int(input("How many numbers do you want to enter? "))
for i in range(count):
    num = int(input(f"Enter integer {i + 1}: "))
    numbers.append(num)

divisible = list(filter(lambda x: x % 3 == 0 and x % 5 == 0, numbers))
print(f"Divisible by 3 and 5: {divisible}")
