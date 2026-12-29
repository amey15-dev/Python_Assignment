from functools import reduce

Maximum = lambda A, B: A if A > B else B

def main():
    Data = [10,45,7,89,23]

    Result = reduce(Maximum, Data)

    print("Maximum element :",Result)


if __name__ == "__main__":
    main()