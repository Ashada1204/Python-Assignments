# Accept an integer from the user
num = int(input("Input: "))

print("Output: ", end="")
# range(num, 0, -1) starts at num, stops before 0, and steps backward by -1
for i in range(num, 0, -1):
    print(i, end=" ")
print()
