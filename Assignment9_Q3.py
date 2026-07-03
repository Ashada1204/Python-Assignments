def Square(No1):
    sqr = 1
    sqr = No1 * No1
    return sqr

def main():
    Val1 = int(input("Enter number"))
    Ret = Square(Val1)
    print("Square is : ",Ret)

if __name__ == "__main__":
    main()