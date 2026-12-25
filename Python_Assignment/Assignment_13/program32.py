def Binary(A):
    if A == 0:
        return "0"

    result = ""

    while A > 0:
        digit = A % 2
        result = str(digit) + result
        A = A // 2

    return result


def main():
    No = int(input("Enter the number :"))
    Answer = Binary(No)
    print("Binary equivalent is :", Answer)


if __name__ == "__main__":
    main()