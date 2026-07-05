numbers = []
count = int(input("How many numbers do you want to enter? "))
for i in range(count):
    num = float(input(f"Enter number {i + 1}: "))
    numbers.append(num)


squares = list(map(lambda x: x ** 2, numbers))
print(f"Squares: {squares}")