def print_binary_equivalent():
    num = int(input("Input: "))
    
    binary_val = bin(num)[2:]
    print(f"Binary equivalent: {binary_val}")

if __name__ == "__main__":
    print_binary_equivalent()
