def SumDigits(A):
    total = 0

    while A > 0:
        digit = A % 10
        total = total + digit
        A = A // 10

    return total


def main():
    No = int(input("Enter the number :"))
    Answer = SumDigits(No)
    print("Sum of digits is :", Answer)


if __name__ == "__main__":
    main()