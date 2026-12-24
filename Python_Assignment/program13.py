def Table(A):
    Data = []

    for i in range(1,11,1):
        y = i * A
        Data.append(y)

    return(Data)


def main():
    No = int(input("Entered the number :"))
    Answer = Table(No)
    print("Table is :",Answer)
  


if __name__ == "__main__":
    main()