from functools import reduce

Addition = lambda A, B: A + B

def main():
    Data = [1,2,3,4,5]

    Result = reduce(Addition, Data)

    print("Addition is :",Result)


if __name__ == "__main__":
    main()