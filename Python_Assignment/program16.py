def Factorial(A):
    fact = 1

    for i in range(1, A + 1):
        fact = fact * i

    return(fact)


def main():
    No = int(input("Enter the number :"))
    Answer = Factorial(No)
    print("Factorial is :", Answer)


if __name__ == "__main__":
    main()