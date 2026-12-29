Even = lambda No: No % 2 == 0

def main():
    Data = [1,2,3,4,5]

    Result = len(list(filter(Even, Data)))

    print("Count of even numbers :",Result)


if __name__ == "__main__":
    main()