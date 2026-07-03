def Factorial(No1):
    fact = 1
    for i in range(1,No1+1):
        fact = fact * i
    return fact

def main():
    Val1 = int(input("Enter number"))
    Ret = Factorial(Val1)
    print("Factorial is : ",Ret)
if __name__ == "__main__":
    main()