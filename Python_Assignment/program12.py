def CheckDivisible(A):
    if(A % 5 == 0 and A % 3 == 0):
       return True 
    else:
       return False 

def main():
    No1 = int(input("Entered the number :"))
    Result =  CheckDivisible(No1)

    if(Result == True):
        print("It is divisible by 5 and 3")
    else:
        print("It is not divisible by 5 and 3")

if __name__ == "__main__":
    main()