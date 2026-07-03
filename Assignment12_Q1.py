def VowelCheck(str):
    if str in ('a', 'e', 'i', 'o', 'u'):
        print("Output: Vowel")
    elif str.isalpha() and len(str) == 1:
        print("Output: Consonant")
    else:
        print("Please enter a single valid alphabet")

def main():
    char = input("Enter a character: ").lower()
    VowelCheck(char)
if __name__ == "__main__":
    main()