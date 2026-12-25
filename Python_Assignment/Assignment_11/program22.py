def Reverse(A):
    rev = 0

    while A > 0:
        digit = A % 10
        rev = rev * 10 + digit
        A = A // 10

    return rev


def main():
    No = int(input("Enter the number :"))
    Answer = Reverse(No)
    print("Reverse is :", Answer)


if __name__ == "__main__":
    main()