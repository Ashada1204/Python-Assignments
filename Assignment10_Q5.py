def Odd(No1):
    for i in range(1,No1 +1):
        if(i % 2 != 0):
            print(i)

def main():
    Val1 = int(input("Enter number: "))
    Odd(Val1)

if __name__ == "__main__":
    main()