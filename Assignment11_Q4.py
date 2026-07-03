def Reverse(No1):
    temp = 0
    while No1 > 0:
        rev = No1 % 10          
        temp = (temp * 10) + rev 
        No1 = No1 // 10         
        
    print("Reverse number is : ", temp)

def main():
    Val1 = int(input("Enter a number: "))
    Reverse(Val1)
    
if __name__ == "__main__":
    main()