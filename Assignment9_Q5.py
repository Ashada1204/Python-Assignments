def Divisibility(No1):
    if(No1 % 3 ==0 and No1 % 5 == 0):
        print("Divisible by 3 and 5")

    else:
        print("Not divisible by 3 and 5")

def main():
    Val1 = int(input("Enter number : "))
    Divisibility(Val1)

if __name__ == "__main__":
    main()