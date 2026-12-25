def CountDigits(A):
    count = 0

    if A == 0:
        return 1

    A = abs(A)

    while A > 0:
        A = A // 10
        count = count + 1

    return count


def main():
    No = int(input("Enter the number :"))
    Answer = CountDigits(No)
    print("Count of digits is :", Answer)


if __name__ == "__main__":
    main()