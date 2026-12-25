def Perfectnum(A):
    sum = 0
    for i in range(1,A,1):

        if(A % i == 0):
            sum = sum + i

    if(sum == A):
        return True    


def main():
    No = int(input("Enter the number :"))
    Answer = Perfectnum(No)

    if(Answer == True):
        print("It is perfect number")
    else:
        print("It is not perfect number")
        



if __name__ == "__main__":
    main()