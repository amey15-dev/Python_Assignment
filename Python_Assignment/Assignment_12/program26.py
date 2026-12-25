
def Addition(A,B):
    return A + B

def Subtraction(A,B):
    return A - B

def Division(A,B):
    return A / B

def Multiplication(A,B):
    return A * B

def main():
    No1 =int(input("Enter the number :"))
    No2 =int(input("Enter the number :"))

    Answer = Addition(No1,No2)
    print("Addition is :",Answer)

    Answer = Subtraction(No1,No2)
    print("Subtraction is :",Answer)


    Answer =  Division(No1,No2)
    print("Division is :",Answer)


    Answer = Multiplication(No1,No2)
    print("Multiplication is :",Answer)




if __name__ == "__main__":
    main()