from functools import reduce

numbers = []
count = int(input("How many numbers do you want to enter? "))
for i in range(count):
    num = float(input(f"Enter number {i + 1}: "))
    numbers.append(num)

total_sum = reduce(lambda x, y: x + y, numbers)
print(f"Sum: {total_sum}")
