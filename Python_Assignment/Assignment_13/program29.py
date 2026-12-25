def Area(A ,B):
    i = A * B
    return i


def main():
    length  = int(input("Enter the length:"))
    width  = int(input("Enter the width:"))

    Answer = Area(length,width)
    print("Area of rectangle :",Answer)

if __name__ == "__main__":
    main()