LongString = lambda Str: len(Str) > 5

def main():
    Data = ["apple","banana","cat","program","python"]

    Result = list(filter(LongString, Data))

    print("Strings longer than 5 :",Result)


if __name__ == "__main__":
    main()