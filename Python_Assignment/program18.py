def Odd(A):
    Data = []

    for i in range(1, A + 1, 2):
        Data.append(i)

    return(Data)


def main():
    No = int(input("Enter the number :"))
    Answer = Odd(No)
    print("Odd numbers are :", Answer)


if __name__ == "__main__":
    main()