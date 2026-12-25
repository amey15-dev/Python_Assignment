def Factors(X):

    for i in range(1,X+1):
        if(X % i == 0 ):
            print(i)


def main():
    No = int(input("Enter the number :"))
    Answer = Factors(No)
 

if __name__ == "__main__":
    main()