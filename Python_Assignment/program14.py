def Summation(A):
    sum =0

    for i in range(A):
        
        sum = sum + i

    return sum

def main():
    No = int(input("Enterd the number :"))
    Answer = Summation(No)
    print("Summation is :",Answer)


if __name__ == "__main__":
    main()