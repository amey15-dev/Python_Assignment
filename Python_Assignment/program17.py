def Even(A):
    Data = []

    for i in range(2, A + 1, 2):
        Data.append(i)

    return(Data)


def main():
    No = int(input("Enter the number :"))
    Answer = Even(No)
    print("Even numbers are :", Answer)


if __name__ == "__main__":
    main()