Divisible = lambda No: No % 3 == 0 and No % 5 == 0

def main():
    Data = [5,9,15,20,30,45]

    Result = list(filter(Divisible, Data))

    print("Divisible by 3 and 5 :",Result)


if __name__ == "__main__":
    main()