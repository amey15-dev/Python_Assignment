def CheckPrime(A):
    if(A < 2):
        return False

    for i in range(2,A):
        if(A % i == 0 ):
         return False
        else:
         return True

def main():
    No = int(input("Enter the number :"))
    Answer = CheckPrime(No)
    if(Answer == True):
        print("It is prime number")
    else:
        print("It is not prime number")    


if __name__ == "__main__":
    main()