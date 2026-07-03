def Prime(No1):
    count = 0
    for i in range (1, No1 + 1):
        if (No1 % i == 0):
            count = count + 1
        
    if (count == 2):
        print("Prime Number")
    else:
        print("Not a Prime number")

def main():
    Val1 = int(input("enter number: "))
    Prime(Val1)
    


if __name__ == "__main__":
    main()