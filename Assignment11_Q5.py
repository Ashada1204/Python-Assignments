def Palindrome(No1):
    original = No1
    temp = 0
    while No1 > 0:
        rev = No1 % 10          
        temp = (temp * 10) + rev 
        No1 = No1 // 10         
    if (original == temp) :
        print("Number is palindrome")
    else:
        print("Number is not plaindrome")

def main():
    Val1 = int(input("Enter a number: "))
    Palindrome(Val1)
    
if __name__ == "__main__":
    main()