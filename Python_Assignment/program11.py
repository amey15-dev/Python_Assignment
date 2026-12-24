def Cube(A):
    result = A*A*A
    return result


def main():
    No1 = int(input("Entered number :"))
    Answer = Cube(No1)
    print("Cube of the entered number :",Answer)


if __name__ == "__main__":
    main()