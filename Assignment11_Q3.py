def Reverse(No1):
    sum = 0
    while No1 > 0:
        digit = No1 % 10
        sum = sum + digit
        No1 = No1 // 10
    print("Sum of digits is : ",sum)
def main():
    Val1 = int(input("Enter a number"))
    Reverse(Val1)

if __name__ == "__main__":
    main()