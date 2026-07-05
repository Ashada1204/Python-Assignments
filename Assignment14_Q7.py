divisible_by_5 = lambda x: x % 5 == 0

num = int(input("Enter an integer to check divisibility by 5: "))
print(f"Divisible by 5? {divisible_by_5(num)}")
