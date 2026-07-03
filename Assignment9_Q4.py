def Cube(No1):
    cube = 1
    cube = No1 * No1 * No1
    return cube

def main():
    Val1 = int(input("Enter number"))
    Ret = Cube(Val1)
    print("Cube is : ",Ret)

if __name__ == "__main__":
    main()