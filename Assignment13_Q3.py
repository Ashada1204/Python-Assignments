def check_perfect_number():
    num = int(input("Input: "))
    
    if num <= 0:
        print("Output: Not a Perfect Number")
        return
        
    divisor_sum = 0
    for i in range(1, num):
        if num % i == 0:
            divisor_sum += i
            
    if divisor_sum == num:
        print("Output: Perfect Number")
    else:
        print("Output: Not a Perfect Number")

if __name__ == "__main__":
    check_perfect_number()
