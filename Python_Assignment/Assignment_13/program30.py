def Area(radius ,pi=3.14):
    i = pi * radius* radius 
    return i


def main():
    No = int(input("Enter the number:"))

    Answer = Area(No)
    print("Area of circle :",Answer)

if __name__ == "__main__":
    main()