def Square(A):
    result = A*A
    return result


def main():
    No1 = int(input("Entered number :"))
    Answer = Square(No1)
    print("Square of the entered number :",Answer)


if __name__ == "__main__":
    main()