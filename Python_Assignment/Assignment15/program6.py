from functools import reduce

Minimum = lambda A, B: A if A < B else B

def main():
    Data = [10,45,7,89,23]

    Result = reduce(Minimum, Data)

    print("Minimum element :",Result)


if __name__ == "__main__":
    main()