Odd = lambda No: No % 2 != 0

def main():
    Data = [1,2,3,4,5]

    Result = list(filter(Odd, Data))

    print("Odd numbers :",Result)


if __name__ == "__main__":
    main()