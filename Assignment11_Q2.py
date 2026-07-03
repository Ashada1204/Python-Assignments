def Count(No1):
    cnt = 0
    while No1 > 0:
        digit = No1 % 10
        cnt = cnt + 1
        No1 = No1 // 10
    print(cnt)
def main():
    Val1 = int(input("Enter number"))
    Count(Val1)

if __name__ == "__main__":
    main()