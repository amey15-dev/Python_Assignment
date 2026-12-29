Square = lambda No: No**2

def main():
    Data = [1,2,3,4,5]

    mdata = list(map(Square , Data))

    print("Data after map :",mdata)


if __name__ == "__main__":
    main()    