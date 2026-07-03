def ChkGreater(No1 , No2):
    if(No1 > No2):
        print(No1 ," is greater.")
        return No1
    elif(No2 > No1):
        print(No2 ," is greater.")
        return No2
    else:
        print("Both are equal.")


def main():
    Value1 = int(input("Enter first number"))
    Value2 = int(input("Enter second number"))
    Ret = ChkGreater(Value1 , Value2)

if __name__ == "__main__":
    main()