def Summation(No1):
    Sum = 0
    for i in range(1,No1+1):
        Sum = Sum + i
    return Sum
def main():
    Val1 = int(input("Enter number"))
    Ret = Summation(Val1)
    print("Summation is : ",Ret)

if __name__ == "__main__":
    main()