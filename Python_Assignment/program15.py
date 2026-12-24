def Sum(A):
    total = 0

    for i in range(1, A + 1):
        total = total + i

    return(total)


def main():
    No = int(input("Enter the number :"))
    Answer = Sum(No)
    print("Sum is :", Answer)


if __name__ == "__main__":
    main()