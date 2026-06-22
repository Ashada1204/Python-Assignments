from sys import getsizeof
def main():
    No = int(input("Enter number"))
    print(type(No))
    print(id(No))
    print(getsizeof(No))


if __name__ == "__main__":
    main()